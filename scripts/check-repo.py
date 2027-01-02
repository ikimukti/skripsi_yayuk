#!/usr/bin/env python3
"""Pemeriksa kelengkapan repo placeholder skripsi_yayuk.

Memeriksa: berkas wajib ada, teks UTF-8, tautan relatif Markdown valid,
dan tidak ada pola secret yang jelas. Bukan build/test aplikasi.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REQUIRED = [
    "README.md", "LICENSE", "AGENTS.md", "CONTRIBUTING.md", "SECURITY.md",
    ".gitignore", ".woodpecker.yaml",
    ".github/ISSUE_TEMPLATE/bug.md",
    ".github/ISSUE_TEMPLATE/fitur.md",
    ".github/ISSUE_TEMPLATE/audit.md",
    ".github/pull_request_template.md",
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
LINK = re.compile(r"\[[^\]]*\]\(([^)]+)\)")

errors = []
for rel in REQUIRED:
    if not (ROOT / rel).is_file():
        errors.append(f"berkas wajib hilang: {rel}")

skipped_binary = 0
for path in sorted(ROOT.rglob("*")):
    if ".git" in path.parts or "__pycache__" in path.parts:
        continue
    rel = path.relative_to(ROOT).as_posix()
    if path.is_symlink():
        try:
            resolved = path.resolve(strict=True)
        except OSError:
            errors.append(f"symlink rusak: {rel}"); continue
        if ROOT not in resolved.parents and resolved != ROOT:
            errors.append(f"symlink keluar repo: {rel}"); continue
    if not path.is_file():
        continue
    if FORBIDDEN_NAME.search(rel) and not rel.endswith((".env.example", ".pub")):
        errors.append(f"nama berkas terlarang: {rel}"); continue
    if path.stat().st_size > MAX_BYTES:
        errors.append(f"berkas melebihi {MAX_BYTES} byte: {rel}"); continue
    if path.suffix.lower() in BINARY_EXT:
        skipped_binary += 1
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
    if path.suffix == ".md":
        for target in LINK.findall(text):
            target = target.split("#")[0].strip()
            if not target or "://" in target or target.startswith("mailto:"):
                continue
            if not (path.parent / target).exists():
                errors.append(f"tautan relatif rusak: {path.relative_to(ROOT)} -> {target}")

if errors:
    print("check-repo GAGAL:")
    for e in errors:
        print(" -", e)
    sys.exit(1)
print(f"check-repo OK: berkas wajib, UTF-8, tautan relatif, pola secret bersih ({skipped_binary} biner dilewati eksplisit)")
