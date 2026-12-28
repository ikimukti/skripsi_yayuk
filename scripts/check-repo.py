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
    re.compile(r"AKIA[0-9A-Z]{16}"),
    re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
]
LINK = re.compile(r"\[[^\]]*\]\(([^)]+)\)")

errors = []
for rel in REQUIRED:
    if not (ROOT / rel).is_file():
        errors.append(f"berkas wajib hilang: {rel}")

for path in sorted(ROOT.rglob("*")):
    if ".git" in path.parts or not path.is_file():
        continue
    try:
        text = path.read_text(encoding="utf-8")
    except (UnicodeDecodeError, OSError):
        continue
    for pat in SECRET_PATTERNS:
        if pat.search(text):
            errors.append(f"pola secret terdeteksi: {path.relative_to(ROOT)}")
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
print("check-repo OK: berkas wajib, UTF-8, tautan relatif, pola secret bersih")
