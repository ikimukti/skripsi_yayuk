#!/usr/bin/env python3
"""Pemeriksa kelengkapan repo placeholder skripsi_yayuk.

Memeriksa: berkas wajib ada, teks UTF-8, tautan relatif Markdown valid
(inline, berjudul, angle-bracket, reference, %20; skema eksternal dan
code block dilewati; target wajib di dalam repo), dan tidak ada pola
secret yang jelas. Bukan build/test aplikasi.
"""
import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
REQUIRED = [
    "README.md", "LICENSE", "AGENTS.md", "CONTRIBUTING.md", "SECURITY.md",
    "CODE_OF_CONDUCT.md", ".gitignore", ".woodpecker.yaml",
    ".editorconfig", ".gitattributes", "renovate.json",
    ".github/CODEOWNERS",
    ".github/ISSUE_TEMPLATE/bug.md",
    ".github/ISSUE_TEMPLATE/fitur.md",
    ".github/ISSUE_TEMPLATE/audit.md",
    ".github/ISSUE_TEMPLATE/config.yml",
    ".github/pull_request_template.md",
    "scripts/check-repo.py",
    "scripts/test_check_repo.py",
]
SECRET_PATTERNS = [
    re.compile(r"gh[pousr]_[A-Za-z0-9]{20,}"),
    re.compile(r"github_pat_[A-Za-z0-9_]{20,}"),
    re.compile(r"AKIA[0-9A-Z]{16}"),
    re.compile(r"xox[baprs]-[A-Za-z0-9-]{10,}"),
    re.compile(r"AIza[0-9A-Za-z_-]{20,}"),
    re.compile(r"eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}"),
    re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |ENCRYPTED |DSA |PGP )?PRIVATE KEY-----"),
]
FORBIDDEN_NAME = re.compile(
    r"(^|/)(\.env($|\.)|\.envrc$|id_rsa|id_ed25519|credentials[^/]*\.json$|secrets\.json$|service-account[^/]*\.json$)"
    r"|\.(pem|key|p12|pfx|ppk|kdbx|sql|sqlite|sqlite3|db|dump|bak)$", re.I)
BINARY_EXT = {".pdf", ".docx", ".xlsx", ".pptx", ".png", ".jpg", ".jpeg", ".gif", ".zip"}
MAX_BYTES = 10 * 1024 * 1024
SCHEME = re.compile(r"^[a-z][a-z0-9+.-]*:", re.I)
INLINE_LINK = re.compile(r"\[[^\]]*\]\(\s*(<[^>]+>|[^)\s]+)(?:\s+\"[^\"]*\")?\s*\)")
REF_DEF = re.compile(r"^\s{0,3}\[([^\]]+)\]:\s*(<[^>]+>|\S+)", re.M)
REF_USE = re.compile(r"\[[^\]]*\]\[([^\]]+)\]")
FENCED = re.compile(r"^```.*?^```", re.M | re.S)
INLINE_CODE = re.compile(r"`[^`]*`")


def link_targets(text):
    """Semua target tautan Markdown di luar code block/inline code."""
    text = INLINE_CODE.sub("", FENCED.sub("", text))
    defs = {m.group(1).strip().lower(): m.group(2) for m in REF_DEF.finditer(text)}
    targets = [m.group(1) for m in INLINE_LINK.finditer(text)]
    targets += list(defs.values())
    for m in REF_USE.finditer(text):
        key = m.group(1).strip().lower()
        if key not in defs:
            targets.append(f"__ref_hilang__:{key}")
    return targets


def check(root):
    errors = []
    for rel in REQUIRED:
        if not (root / rel).is_file():
            errors.append(f"berkas wajib hilang: {rel}")
    root_resolved = root.resolve()
    for path in sorted(root.rglob("*")):
        if ".git" in path.parts or "__pycache__" in path.parts:
            continue
        rel = path.relative_to(root).as_posix()
        if path.is_symlink():
            try:
                resolved = path.resolve(strict=True)
            except OSError:
                errors.append(f"symlink rusak: {rel}"); continue
            if root_resolved not in resolved.parents and resolved != root_resolved:
                errors.append(f"symlink keluar repo: {rel}"); continue
        if not path.is_file():
            continue
        if FORBIDDEN_NAME.search(rel) and not rel.endswith((".env.example", ".pub")):
            errors.append(f"nama berkas terlarang: {rel}"); continue
        if path.stat().st_size > MAX_BYTES:
            errors.append(f"berkas melebihi {MAX_BYTES} byte: {rel}"); continue
        if path.suffix.lower() in BINARY_EXT:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            errors.append(f"berkas teks gagal dibaca UTF-8 (fail-closed): {rel}")
            continue
        for lineno, line in enumerate(text.splitlines(), 1):
            for pat in SECRET_PATTERNS:
                if pat.search(line):
                    errors.append(f"pola secret terdeteksi: {rel}:{lineno} (nilai disamarkan)")
        if path.suffix.lower() in (".md", ".markdown"):
            for raw in link_targets(text):
                if raw.startswith("__ref_hilang__:"):
                    errors.append(f"definisi reference link hilang: {rel} -> [{raw.split(':',1)[1]}]")
                    continue
                target = raw.strip()
                if target.startswith("<") and target.endswith(">"):
                    target = target[1:-1]
                target = unquote(target.split("#")[0].strip())
                if not target or SCHEME.match(target) or target.startswith("//"):
                    continue
                resolved = (path.parent / target).resolve()
                if root_resolved not in resolved.parents and resolved != root_resolved:
                    errors.append(f"tautan keluar repo: {rel} -> {raw}")
                elif not resolved.exists():
                    errors.append(f"tautan relatif rusak: {rel} -> {raw}")
    return errors


def main():
    errors = check(ROOT)
    if errors:
        print("check-repo GAGAL:", file=sys.stderr)
        for e in errors:
            print(" -", e, file=sys.stderr)
        return 1
    print("check-repo OK: berkas wajib lengkap, UTF-8, tautan relatif valid, pola secret bersih")
    return 0


if __name__ == "__main__":
    sys.exit(main())
