#!/usr/bin/env python3
"""Write the files of one commit to a folder as plain data, for the trusted content scan.

The commit may come from a stranger's fork, and the job that reads it holds a token. So nothing is
checked out: the objects are fetched into a bare repository, and each blob is written as an ordinary,
non-executable file. No hooks, filters, attributes, or symbolic links of that commit take effect. The
git index of the output folder records the original file modes, so the policy checker still reports
symbolic links, submodules, and executable bits.

Usage: fetch-untrusted-tree.py --url https://github.com/OWNER/REPO.git --sha <40 hex> --out pr
"""

from __future__ import annotations

import argparse
import io
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

MAX_FILES = 10_000
MAX_FILE_BYTES = 5_000_000
MAX_TOTAL_BYTES = 100_000_000
FILE_MODES = {"100644", "100755", "120000"}


class Refused(Exception):
    pass


def git(directory: Path, *args: str, data: bytes | None = None) -> bytes:
    environment = {**os.environ, "GIT_TERMINAL_PROMPT": "0"}
    return subprocess.run(["git", "-C", str(directory), *args], input=data, env=environment,
                          capture_output=True, check=True).stdout


def safe_path(path: str) -> bool:
    """A repository path that stays inside the output folder and cannot become git's own data."""
    parts = path.split("/")
    if "\\" in path or "\0" in path or ":" in parts[0]:
        return False
    return all(part not in {"", ".", ".."} and part.rstrip(". ").lower() not in {".git", "git~1"} for part in parts)


def read_blobs(directory: Path, blobs: list[str]):
    """Yield the bytes of each blob, in order, from one git process."""
    wanted = "".join(f"{blob}\n" for blob in blobs).encode("ascii")
    stream = io.BytesIO(git(directory, "cat-file", "--batch", data=wanted))
    for blob in blobs:
        header = stream.readline().split()
        if len(header) != 3 or header[0] != blob.encode("ascii") or header[1] != b"blob":
            raise Refused(f"object {blob} could not be read")
        yield stream.read(int(header[2]))
        stream.read(1)  # the newline git adds after each object


def fetch(url: str, sha: str, out: Path) -> int:
    if not re.fullmatch(r"[0-9a-f]{40}", sha):
        raise Refused("the commit must be a full 40-character SHA")
    if out.exists() and any(out.iterdir()):
        raise Refused(f"{out} is not empty")
    with tempfile.TemporaryDirectory() as temporary:
        bare = Path(temporary)
        git(bare, "init", "--quiet", "--bare")
        git(bare, "fetch", "--quiet", "--depth=1", "--no-tags", "--", url, sha)
        entries = []
        total = 0
        for record in filter(None, git(bare, "ls-tree", "-r", "-z", "-l", "--full-tree", sha).split(b"\0")):
            meta, raw_path = record.split(b"\t", 1)
            mode, _kind, blob, size = meta.decode("ascii").split()
            try:
                path = raw_path.decode("utf-8")
            except UnicodeDecodeError as error:
                raise Refused("a file name is not valid UTF-8") from error
            if not safe_path(path):
                raise Refused(f"unsafe file name: {path!r}")
            if mode in FILE_MODES:
                total += int(size)
                if int(size) > MAX_FILE_BYTES:
                    raise Refused(f"{path!r} is larger than {MAX_FILE_BYTES} bytes")
            elif mode != "160000":
                raise Refused(f"{path!r} has an unknown file mode {mode}")
            entries.append((mode, blob, path))
        if len(entries) > MAX_FILES or total > MAX_TOTAL_BYTES:
            raise Refused(f"the commit is too large to scan ({len(entries)} files, {total} bytes)")

        out.mkdir(parents=True, exist_ok=True)
        git(out, "init", "--quiet")
        files = [(blob, path) for mode, blob, path in entries if mode != "160000"]
        for (_, path), content in zip(files, read_blobs(bare, [blob for blob, _ in files]), strict=True):
            target = out / path
            target.parent.mkdir(parents=True, exist_ok=True)
            with open(target, "xb") as handle:  # "x": never overwrite, for example names that differ only in case
                handle.write(content)
        index = b"".join(f"{mode} {blob}\t{path}".encode("utf-8") + b"\0" for mode, blob, path in entries)
        git(out, "update-index", "-z", "--index-info", data=index)
    return len(entries)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--url", required=True, help="repository to fetch the commit from")
    parser.add_argument("--sha", required=True, help="full commit SHA")
    parser.add_argument("--out", required=True, type=Path, help="empty or missing folder to write the files to")
    args = parser.parse_args()
    try:
        count = fetch(args.url, args.sha, args.out)
    except Refused as error:
        print(f"Not scanned: {error}")
        return 1
    except subprocess.CalledProcessError as error:
        print(f"Not scanned: git failed: {error.stderr.decode('utf-8', 'replace').strip()[:500]}")
        return 1
    print(f"Wrote {count} files of {args.sha[:12]} to {args.out} as data.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
