#!/usr/bin/env python3
"""Fixture tests for scripts/fetch-untrusted-tree.py, using local repositories only."""

from __future__ import annotations

import importlib.util
import subprocess
import sys
import tempfile
from pathlib import Path


def load(name: str):
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), Path(__file__).with_name(f"{name}.py"))
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


fetcher = load("fetch-untrusted-tree")
policy = load("validate-repository-policy")


def git(root: Path, *args: str, data: bytes | None = None) -> str:
    return subprocess.run(["git", "-C", str(root), "-c", "user.name=t", "-c", "user.email=t@example.com",
                           "-c", "core.autocrlf=false", *args], input=data, capture_output=True, check=True
                          ).stdout.decode().strip()


# A commit with an ordinary file, an executable bit, a symbolic link, a submodule, and attributes that
# would rewrite files on checkout. Modes are written straight to the index, so this runs on any system.
source = Path(tempfile.mkdtemp())
git(source, "init", "--quiet")
git(source, "config", "uploadpack.allowAnySHA1InWant", "true")


def blob(content: bytes) -> str:
    return git(source, "hash-object", "-w", "--stdin", data=content)


for mode, path, content in (
    ("100644", "knowledge/a.md", b"# A\n\n[x](javascript:alert(1))\n"),
    ("100644", ".gitattributes", b"* text eol=crlf\n"),
    ("100755", "examples/run.py", b"print('x')\n"),
    ("120000", "knowledge/link.md", b"/etc/passwd"),
):
    git(source, "update-index", "--add", "--cacheinfo", f"{mode},{blob(content)},{path}")
git(source, "update-index", "--add", "--cacheinfo", f"160000,{'1' * 40},vendor")
git(source, "commit", "--quiet", "-m", "fixture")
sha = git(source, "rev-parse", "HEAD")

out = Path(tempfile.mkdtemp()) / "pr"
assert fetcher.fetch(str(source), sha, out) == 5
assert (out / "knowledge/a.md").read_bytes() == b"# A\n\n[x](javascript:alert(1))\n", "no line-ending filters"
assert not (out / "knowledge/link.md").is_symlink() and (out / "knowledge/link.md").read_bytes() == b"/etc/passwd"
assert not (out / "vendor").exists()
found = {(finding.path, finding.rule) for finding in policy.validate(out)}
for expected in (("knowledge/a.md", "link-safety"), ("examples/run.py", "file-type"),
                 ("knowledge/link.md", "file-type"), ("vendor", "file-type")):
    assert expected in found, f"{expected} missing from {sorted(found)}"


def refused(call) -> bool:
    try:
        call()
    except fetcher.Refused:
        return True
    return False


assert refused(lambda: fetcher.fetch(str(source), "main", Path(tempfile.mkdtemp()) / "pr")), "a branch name"
assert refused(lambda: fetcher.fetch(str(source), "--upload-pack=x", Path(tempfile.mkdtemp()) / "pr")), "an option"
assert refused(lambda: fetcher.fetch(str(source), sha, out)), "a folder that is not empty"
for path in ("../x", "a/../../x", "/etc/x", ".git/config", "a/.GIT/hooks/x", "a/.git./x", "git~1/x", "a\\..\\x", "C:/x", "a//b"):
    assert not fetcher.safe_path(path), path
for path in ("knowledge/a.md", ".github/workflows/x.yml", ".gitignore", "a/b..c.md"):
    assert fetcher.safe_path(path), path

print("Untrusted-tree fixtures passed.")
