"""Install pinned Linux/Windows amd64 encryption tools into an empty directory."""

import argparse
import hashlib
import io
import json
from pathlib import Path
import platform
import tarfile
import urllib.request
import zipfile


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--directory", type=Path, required=True)
    args = parser.parse_args()
    system = platform.system().lower()
    if system not in ("linux", "windows") or platform.machine().lower() not in ("amd64", "x86_64"):
        raise SystemExit("Supported platforms: Linux amd64 and Windows amd64")
    target = args.directory.resolve()
    target.mkdir(parents=True, exist_ok=True)
    if any(target.iterdir()):
        raise SystemExit("Refusing to overwrite a nonempty tools directory")
    manifest = json.loads(Path(__file__).with_name("lab-versions.json").read_text(encoding="utf-8"))
    for tool in manifest[system]:
        request = urllib.request.Request(tool["url"], headers={"User-Agent": "KnowledgeBaseLab"})
        with urllib.request.urlopen(request, timeout=90) as response:
            data = response.read()
        if hashlib.sha256(data).hexdigest() != tool["sha256"]:
            raise RuntimeError("Official release digest mismatch: " + tool["name"])
        if tool["archive"] == "zip":
            with zipfile.ZipFile(io.BytesIO(data)) as archive:
                names = [name for name in archive.namelist() if Path(name).name == tool["name"]]
                if len(names) != 1:
                    raise RuntimeError("Expected exactly one tool archive member")
                data = archive.read(names[0])
        elif tool["archive"] == "tar.gz":
            with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as archive:
                members = [m for m in archive.getmembers() if m.isfile() and Path(m.name).name == tool["name"]]
                if len(members) != 1:
                    raise RuntimeError("Expected exactly one tool archive member")
                data = archive.extractfile(members[0]).read()
        destination = target / tool["name"]
        destination.write_bytes(data)
        if system == "linux":
            destination.chmod(0o755)
        print("Installed", tool["name"], tool["version"], "with verified release SHA256")


if __name__ == "__main__":
    main()
