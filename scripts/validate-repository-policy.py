#!/usr/bin/env python3
"""Enforce the repository content policy: allowed files, safe Markdown, and safe links.

The policy is documented in governance/content-policy.md. This checker only reads
files; it never executes repository content, so it is safe to run on untrusted
pull-request files with --root.

Markdown is parsed, not matched line by line: a link whose text wraps over two
lines, an entity-encoded scheme, or nested brackets must be seen the way a
renderer sees them. scripts/markdown-nodes.mjs does the parsing with micromark,
which the website uses to render these pages. Install what the checker needs with:
    python3 -m pip install --require-hashes -r scripts/requirements-policy.txt
    npm ci --prefix scripts --ignore-scripts
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
import unicodedata
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import urlsplit

import yaml

KNOWLEDGE_EXTENSIONS = {".md"}
TEXT_EXTENSIONS = {
    ".md", ".py", ".mjs", ".ts", ".json", ".jsonc", ".jsonl", ".yaml", ".yml",
    ".toml", ".txt", ".tf", ".hcl", ".rego", ".csv", ".sha256", ".example",
}
NAMED_TEXT_FILES = {".gitignore", ".gitattributes", "Dockerfile", "CODEOWNERS", "LICENSE"}
EXECUTABLE_ALLOWED_PREFIXES = ("scripts/",)
# Inner extensions that disguise executables, archives, or media (for example report.pdf.md).
DANGEROUS_EXTENSIONS = {
    "exe", "dll", "so", "dylib", "bin", "com", "scr", "msi", "msp", "bat", "cmd", "ps1", "psm1",
    "vbs", "vbe", "jse", "wsf", "hta", "cpl", "jar", "apk", "app", "dmg", "pkg", "deb", "rpm",
    "iso", "img", "zip", "tar", "gz", "tgz", "bz2", "xz", "7z", "rar", "sh", "bash", "zsh",
    "lnk", "reg", "docm", "xlsm", "pptm", "pdf", "doc", "docx", "xls", "xlsx", "ppt", "pptx",
    "png", "jpg", "jpeg", "gif", "webp", "bmp", "svg", "ico", "tif", "tiff", "heic",
    "mp4", "mov", "avi", "mkv", "webm", "wmv", "flv", "mp3", "wav", "ogg", "flac", "m4a",
}
# Images (beta 11 of the website): only WebP files made by the contributor studio's image pipeline, in an images/ folder
# next to the page that shows them, with a plain name, at most 2048 px a side, one frame, and a description in the page.
KNOWLEDGE_IMAGE = re.compile(r"^knowledge/(?:[a-z0-9][a-z0-9._-]*/)+images/[a-z0-9][a-z0-9-]{0,79}\.webp$")
IMAGE_LINK = re.compile(r"^images/[a-z0-9][a-z0-9-]{0,79}\.webp$")
MAX_BYTES_IMAGE = 2_000_000
MAX_IMAGE_SIDE = 2048
ALT_MAX = 300
MAX_BYTES_DEFAULT = 1_000_000
MAX_BYTES_KNOWLEDGE = 100_000
IGNORED_PREFIXES = (".git/", "node_modules/")

# Raw HTML is not needed in this text-only knowledge base; these elements are harmless.
ALLOWED_HTML = {"br", "details", "summary", "kbd", "sub", "sup"}
ALLOWED_SCHEMES = {"https", "mailto"}
HTTP_ALLOWED_HOSTS = {"localhost", "127.0.0.1", "example.com", "www.example.com"}
URL_SHORTENERS = {
    "bit.ly", "tinyurl.com", "t.co", "goo.gl", "ow.ly", "is.gd", "buff.ly", "rebrand.ly",
    "cutt.ly", "shorturl.at", "rb.gy", "t.ly", "tiny.cc", "lnkd.in", "s.id", "v.gd", "shorturl.com",
}
# Hosts that serve arbitrary user content; only individually approved URL prefixes pass.
RESTRICTED_HOSTS = {
    "youtube.com", "youtu.be", "vimeo.com", "dailymotion.com", "tiktok.com", "twitch.tv",
    "instagram.com", "facebook.com", "x.com", "twitter.com", "reddit.com", "imgur.com",
    "raw.githubusercontent.com", "gist.github.com", "gist.githubusercontent.com",
    "objects.githubusercontent.com", "user-images.githubusercontent.com",
    "drive.google.com", "docs.google.com", "dropbox.com", "mega.nz", "mediafire.com",
    "wetransfer.com", "pastebin.com", "paste.ee", "hastebin.com", "discord.gg", "t.me",
}
DOWNLOAD_EXTENSIONS = DANGEROUS_EXTENSIONS - {"pdf", "svg", "png", "jpg", "jpeg", "gif", "webp"}
BIDI_CONTROLS = re.compile("[\\u202a-\\u202e\\u2066-\\u2069\\u200e\\u200f\\u061c]")
INVISIBLE = re.compile("[\\u200b\\u200c\\u200d\\u2060\\ufeff]")

HTML_COMMENT = re.compile(r"<!--(?:-?>|.*?(?:--!?>|\Z))", re.DOTALL)
HTML_OPEN = re.compile(r"<(/?)([A-Za-z][A-Za-z0-9-]*)")
BARE_URL = re.compile(r"\b((?:https?|ftp)://[^\s<>()\[\]\"'`]+)", re.IGNORECASE)
PARSER = Path(__file__).with_name("markdown-nodes.mjs")
SCHEME = re.compile(r"^[a-zA-Z][a-zA-Z0-9+.-]*:")
IP_HOST = re.compile(r"^(?:\d{1,3}\.){3}\d{1,3}$|^\[?[0-9a-f:]+\]?$", re.IGNORECASE)


@dataclass(frozen=True)
class Finding:
    path: str
    line: int
    rule: str
    message: str

    def render(self) -> str:
        location = f"{self.path}:{self.line}" if self.line else self.path
        return f"{location}: [{self.rule}] {self.message}"


def list_files(root: Path) -> list[tuple[str, str]]:
    """Return (mode, path) for tracked and untracked, non-ignored files."""
    try:
        staged = subprocess.run(
            ["git", "-C", str(root), "ls-files", "-s", "-z"], capture_output=True, check=True
        ).stdout.decode("utf-8", "surrogateescape")
        others = subprocess.run(
            ["git", "-C", str(root), "ls-files", "-z", "--others", "--exclude-standard"],
            capture_output=True, check=True,
        ).stdout.decode("utf-8", "surrogateescape")
    except (OSError, subprocess.CalledProcessError):
        return walk_files(root)
    entries: dict[str, str] = {}
    for record in filter(None, staged.split("\0")):
        meta, path = record.split("\t", 1)
        entries[path] = meta.split()[0]
    for path in filter(None, others.split("\0")):
        entries.setdefault(path, mode_of(root / path))
    return sorted((mode, path) for path, mode in entries.items()
                  if not path.startswith(IGNORED_PREFIXES) and (root / path).exists() or mode == "160000")


def walk_files(root: Path) -> list[tuple[str, str]]:
    found = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in {".git", "node_modules"}]
        for name in filenames:
            full = Path(dirpath) / name
            found.append((mode_of(full), full.relative_to(root).as_posix()))
    return sorted(found)


def mode_of(path: Path) -> str:
    if path.is_symlink():
        return "120000"
    return "100755" if os.access(path, os.X_OK) and path.is_file() else "100644"


def load_list(path: Path) -> set[str]:
    if not path.is_file():
        return set()
    return {line.split("#", 1)[0].strip().lower() for line in path.read_text(encoding="utf-8").splitlines()} - {""}


def webp_size(data: bytes) -> tuple[int, int, bool] | None:
    """Width, height and whether it is animated, for a WebP file; None when it is not one."""
    if len(data) < 30 or data[:4] != b"RIFF" or data[8:12] != b"WEBP":
        return None
    chunk = data[12:16]
    if chunk == b"VP8 " and data[23:26] == b"\x9d\x01\x2a":
        return int.from_bytes(data[26:28], "little") & 0x3FFF, int.from_bytes(data[28:30], "little") & 0x3FFF, False
    if chunk == b"VP8L" and data[20] == 0x2F:
        bits = int.from_bytes(data[21:25], "little")
        return (bits & 0x3FFF) + 1, ((bits >> 14) & 0x3FFF) + 1, False
    if chunk == b"VP8X":
        return int.from_bytes(data[24:27], "little") + 1, int.from_bytes(data[27:30], "little") + 1, bool(data[20] & 0x02)
    return None


def check_image(root: Path, mode: str, rel: str) -> list[Finding]:
    """A page image: a real, still WebP of bounded size, not executable."""
    findings: list[Finding] = []
    if mode == "100755":
        findings.append(Finding(rel, 0, "file-type", "executable permission is only allowed for maintained scripts/"))
    data = (root / rel).read_bytes()
    if len(data) > MAX_BYTES_IMAGE:
        findings.append(Finding(rel, 0, "file-size", f"{len(data)} bytes exceeds the {MAX_BYTES_IMAGE}-byte limit for images"))
    size = webp_size(data)
    if size is None:
        return findings + [Finding(rel, 0, "media", "an image must be a WebP file made by the contributor studio")]
    width, height, animated = size
    if animated:
        findings.append(Finding(rel, 0, "media", "animated images are not allowed"))
    if max(width, height) > MAX_IMAGE_SIDE:
        findings.append(Finding(rel, 0, "media", f"images may be at most {MAX_IMAGE_SIDE} px a side ({width} x {height})"))
    return findings


def check_file(root: Path, mode: str, rel: str) -> list[Finding]:
    findings: list[Finding] = []
    name = rel.rsplit("/", 1)[-1]
    suffix = Path(name).suffix.lower()
    if mode == "160000":
        return [Finding(rel, 0, "file-type", "git submodules are not allowed")]
    if mode == "120000":
        return [Finding(rel, 0, "file-type", "symbolic links are not allowed")]
    if KNOWLEDGE_IMAGE.match(rel):
        return check_image(root, mode, rel)
    if mode == "100755" and not rel.startswith(EXECUTABLE_ALLOWED_PREFIXES):
        findings.append(Finding(rel, 0, "file-type", "executable permission is only allowed for maintained scripts/"))
    if rel.startswith("knowledge/") and suffix not in KNOWLEDGE_EXTENSIONS:
        findings.append(Finding(rel, 0, "file-type", "the knowledge bundle accepts Markdown (.md) files only; put runnable lab files in examples/"))
    elif suffix not in TEXT_EXTENSIONS and name not in NAMED_TEXT_FILES:
        findings.append(Finding(rel, 0, "file-type", f"file type {suffix or name!r} is not on the text-file allowlist"))
    inner = [part.lower() for part in name.split(".")[1:-1]]
    if any(part in DANGEROUS_EXTENSIONS for part in inner):
        findings.append(Finding(rel, 0, "file-type", "file name hides an executable, archive, document, or media extension"))

    data = (root / rel).read_bytes()
    limit = MAX_BYTES_KNOWLEDGE if rel.startswith("knowledge/") else MAX_BYTES_DEFAULT
    if len(data) > limit:
        findings.append(Finding(rel, 0, "file-size", f"{len(data)} bytes exceeds the {limit}-byte limit"))
    if b"\0" in data:
        return findings + [Finding(rel, 0, "binary", "binary content (NUL bytes) is not allowed")]
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        return findings + [Finding(rel, 0, "binary", "file is not valid UTF-8 text")]
    for number, line in enumerate(text.splitlines(), 1):
        if BIDI_CONTROLS.search(line):
            findings.append(Finding(rel, number, "hidden-unicode", "bidirectional control character can disguise text or code"))
        if suffix == ".md" and INVISIBLE.search(line):
            findings.append(Finding(rel, number, "hidden-unicode", "invisible zero-width character in Markdown"))
    return findings


def host_matches(host: str, domains: set[str]) -> bool:
    return any(host == domain or host.endswith("." + domain) for domain in domains)


def check_url(url: str, allowed_domains: set[str], allowed_prefixes: set[str] = frozenset()) -> str | None:
    url = url.rstrip(".,;:!?*_")
    if "\\" in url:
        return "backslashes in a link change which host a browser opens"
    try:
        parts = urlsplit(url)
    except ValueError:
        return "link cannot be parsed"
    scheme = parts.scheme.lower()
    if scheme not in ALLOWED_SCHEMES and scheme != "http":
        return f"link scheme {scheme!r} is not allowed"
    if scheme == "mailto":
        return None
    host = (parts.hostname or "").lower()
    if not host:
        return "link has no host"
    if "%" in parts.netloc:
        return "encoded characters are not allowed in a host name"
    if parts.username or parts.password or "@" in parts.netloc:
        return "links must not contain user information before the host"
    if scheme == "http" and host not in HTTP_ALLOWED_HOSTS:
        return "use https:// links (http:// is only allowed for localhost and example.com)"
    if host in HTTP_ALLOWED_HOSTS:
        return None
    if not host.isascii() or "xn--" in host:
        return "internationalized or punycode host names are not allowed (homograph risk)"
    if IP_HOST.match(host):
        return "links to raw IP addresses are not allowed"
    if host in URL_SHORTENERS:
        return "URL shorteners hide the destination; link to the real page"
    last = parts.path.rsplit("/", 1)[-1].lower()
    if "." in last and last.rsplit(".", 1)[-1] in DOWNLOAD_EXTENSIONS:
        return "links that download executables, archives, or media files are not allowed"
    if any(url.lower().startswith(prefix) for prefix in allowed_prefixes):
        return None
    if host_matches(host, RESTRICTED_HOSTS):
        return f"host {host!r} serves arbitrary user content; approve the exact URL in governance/policy/allowed-link-prefixes.txt"
    if not host_matches(host, allowed_domains):
        return f"domain {host!r} is not in governance/policy/allowed-link-domains.txt; a maintainer must review and add it"
    return None


def split_frontmatter(markdown: str) -> tuple[str, str]:
    """Return (frontmatter, body). The body keeps the line numbers of the file."""
    lines = markdown.split("\n")
    if lines[0].rstrip() != "---":
        return "", markdown
    for index in range(1, len(lines)):
        if lines[index].rstrip() == "---":
            return "\n".join(lines[1:index]), "\n" * (index + 1) + "\n".join(lines[index + 1:])
    return "", markdown


def parse_documents(documents: list[str]) -> list[list[dict]]:
    """The links, images, raw HTML, and text of each Markdown document, without its frontmatter."""
    bodies = [split_frontmatter(document)[1] for document in documents]
    result = subprocess.run(["node", str(PARSER)], input=json.dumps(bodies).encode("utf-8"), capture_output=True)
    if result.returncode != 0:
        # Never carry on without the parse: no links read is not the same as no bad links.
        error = result.stderr.decode("utf-8", "replace").strip()[-1500:]
        raise RuntimeError(f"the Markdown parser failed (npm ci --prefix scripts --ignore-scripts):\n{error}")
    return json.loads(result.stdout)


def link_problem(url: str, allowed_domains: set[str], allowed_prefixes: set[str]) -> str | None:
    """Judge one link destination. Relative links are left to the local-link validator."""
    # Browsers ignore tabs and line breaks inside an address, and spaces or control characters around it.
    cleaned = re.sub(r"[\t\r\n]", "", url).strip("".join(map(chr, range(33))))
    if re.match(r"^[/\\]{2}", cleaned):
        return "protocol-relative links hide the scheme; write https://"
    if not SCHEME.match(cleaned):
        return None
    if cleaned != url:
        return "link address has hidden or surrounding whitespace"
    return check_url(cleaned, allowed_domains, allowed_prefixes)


def check_frontmatter(rel: str, frontmatter: str, allowed_domains: set[str], allowed_prefixes: set[str]) -> list[Finding]:
    """Addresses in frontmatter are published as links too, above all sources[].resource."""
    if not frontmatter.strip():
        return []
    try:
        data = yaml.safe_load(frontmatter)
    except (yaml.YAMLError, ValueError, RecursionError):
        return [Finding(rel, 1, "frontmatter", "frontmatter is not valid YAML, so its links cannot be checked")]
    findings: list[Finding] = []
    visited: set[int] = set()
    pending: list[tuple[str, object]] = [("", data)]
    while pending:
        key, value = pending.pop()
        if isinstance(value, (dict, list)):
            if id(value) in visited:
                continue  # YAML aliases can repeat or nest a value
            visited.add(id(value))
            pending += [(str(k), v) for k, v in value.items()] if isinstance(value, dict) else [(key, v) for v in value]
            continue
        if not isinstance(value, str):
            continue
        is_resource = key == "resource"
        looks_like_link = re.match(r"^\s*(?:(?:javascript|data|vbscript|file)\s*:|[a-z][a-z0-9+.-]*://\S*\s*$|//)", value, re.IGNORECASE)
        if not (is_resource or looks_like_link):
            continue
        problem = link_problem(value, allowed_domains, allowed_prefixes)
        if not problem and is_resource and rel.startswith("knowledge/") and not value.lower().startswith("https://"):
            problem = "a knowledge page's source must be an https:// address"
        if problem:
            findings.append(Finding(rel, 1, "link-safety", f"{problem}: {value[:120]!r} (frontmatter {key})"))
    return sorted(findings, key=lambda finding: finding.message)


def check_markdown(rel: str, markdown: str, allowed_domains: set[str], allowed_prefixes: set[str] = frozenset(),
                   nodes: list[dict] | None = None) -> list[Finding]:
    findings = check_frontmatter(rel, split_frontmatter(markdown)[0], allowed_domains, allowed_prefixes)
    if nodes is None:
        nodes = parse_documents([markdown])[0]

    def link(line: int, url: str) -> None:
        problem = link_problem(url, allowed_domains, allowed_prefixes)
        if problem:
            findings.append(Finding(rel, line, "link-safety", f"{problem}: {url[:120]!r}"))

    def text_links(line: int, text: str) -> None:
        for match in BARE_URL.finditer(text):
            link(line + text.count("\n", 0, match.start()), match.group(1))

    def raw_html(line: int, html: str) -> None:
        # Comments are blanked but keep their line breaks, so line numbers stay right.
        html = HTML_COMMENT.sub(lambda match: "\n" * match.group(0).count("\n"), html)
        reported: set[str] = set()
        for tag in HTML_OPEN.finditer(html):
            name = tag.group(2).lower()
            at = line + html.count("\n", 0, tag.start())
            if name in reported:
                continue  # report each element once per block, not its closing tag again
            if name not in ALLOWED_HTML:
                findings.append(Finding(rel, at, "raw-html", f"raw HTML <{name}> is not allowed outside code blocks"))
            elif not re.match(r"</?[A-Za-z0-9-]+\s*/?>", html[tag.start():]):
                findings.append(Finding(rel, at, "raw-html", f"attributes on <{name}> are not allowed"))
            else:
                continue
            reported.add(name)
        text_links(line, html)

    for node in nodes:
        kind, line, value = node["kind"], node["line"], node["value"]
        if kind == "link":
            link(line, value)
        elif kind == "image":
            alt = str(node.get("alt", "")).strip()
            if not (rel.startswith("knowledge/") and IMAGE_LINK.match(value) and "alt" in node):
                findings.append(Finding(rel, line, "media", "only images from the contributor studio are allowed, written ![description](images/name.webp); otherwise describe the idea in text or use a Mermaid diagram"))
            elif len(alt) < 3 or len(alt) > ALT_MAX:
                findings.append(Finding(rel, line, "media", f"an image needs a description of what it shows (alt text, 3 to {ALT_MAX} characters)"))
        elif kind == "html":
            raw_html(line, value)
        else:
            text_links(line, value)
    return list(dict.fromkeys(findings))


def validate(root: Path, policy_root: Path | None = None) -> list[Finding]:
    root = root.resolve()
    policy = (policy_root or root).resolve()
    allowed_domains = load_list(policy / "governance/policy/allowed-link-domains.txt")
    allowed_prefixes = load_list(policy / "governance/policy/allowed-link-prefixes.txt")
    findings: list[Finding] = []
    documents: list[tuple[str, str]] = []
    for mode, rel in list_files(root):
        file_findings = check_file(root, mode, rel)
        findings += file_findings
        blocking = any(f.rule in {"binary"} for f in file_findings) or mode in {"120000", "160000"}
        if rel.endswith(".md") and not blocking:
            documents.append((rel, unicodedata.normalize("NFC", (root / rel).read_text(encoding="utf-8"))))
    for (rel, text), nodes in zip(documents, parse_documents([text for _, text in documents]), strict=True):
        findings += check_markdown(rel, text, allowed_domains, allowed_prefixes, nodes)
    return sorted(findings, key=lambda finding: finding.path)  # each file's findings stay together


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=".", type=Path, help="repository checkout to scan (read-only)")
    parser.add_argument("--policy-root", type=Path, help="trusted checkout that supplies governance/policy lists (default: --root)")
    parser.add_argument("--json", type=Path, help="also write findings as JSON")
    args = parser.parse_args()
    findings = validate(args.root, args.policy_root)
    if args.json:
        args.json.write_text(json.dumps([f.__dict__ for f in findings], indent=2) + "\n", encoding="utf-8")
    for finding in findings:
        print(finding.render())
    if findings:
        print(f"Repository policy failed with {len(findings)} finding(s). See governance/content-policy.md.")
        return 1
    print("Repository policy passed: allowed file types, safe Markdown, and safe links.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
