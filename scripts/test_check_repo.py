#!/usr/bin/env python3
"""Self-test scripts/check-repo.py dengan fixture temp-dir (stdlib saja)."""
import importlib.util
import pathlib
import tempfile
import unittest

spec = importlib.util.spec_from_file_location(
    "check_repo", pathlib.Path(__file__).with_name("check-repo.py"))
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


def make_root(td, extra=None):
    root = pathlib.Path(td)
    for rel in mod.REQUIRED:
        p = root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text("isi\n", encoding="utf-8")
    for rel, content in (extra or {}).items():
        p = root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        if isinstance(content, bytes):
            p.write_bytes(content)
        else:
            p.write_text(content, encoding="utf-8")
    return root


class CheckRepoTest(unittest.TestCase):
    def run_check(self, extra=None):
        with tempfile.TemporaryDirectory() as td:
            return mod.check(make_root(td, extra))

    def test_repo_lengkap_lolos(self):
        self.assertEqual(self.run_check(), [])

    def test_berkas_wajib_hilang(self):
        with tempfile.TemporaryDirectory() as td:
            root = make_root(td)
            (root / ".editorconfig").unlink()
            self.assertTrue(any(".editorconfig" in e for e in mod.check(root)))

    def test_pola_secret_ditolak(self):
        fake = "ghp_" + "A" * 30
        errs = self.run_check({"catatan.md": f"token {fake}\n"})
        self.assertTrue(any("pola secret" in e for e in errs))
        self.assertFalse(any(fake in e for e in errs))

    def test_non_utf8_ditolak(self):
        errs = self.run_check({"catatan.md": b"\xff\xfe rusak"})
        self.assertTrue(any("UTF-8" in e for e in errs))

    def test_env_ditolak(self):
        errs = self.run_check({".env": "X=1\n"})
        self.assertTrue(any("terlarang" in e for e in errs))

    def test_symlink_keluar_ditolak(self):
        with tempfile.TemporaryDirectory() as td:
            root = make_root(td)
            (root / "tautan.md").symlink_to("/etc/hostname")
            self.assertTrue(any("symlink keluar" in e for e in mod.check(root)))

    def test_tautan_sah_berbagai_bentuk(self):
        md = ("[a](README.md \"judul\") [b](<file spasi.md>) [c](file%20spasi.md) "
              "[d][ref] [e](https://example.com) [f](tel:+62000) [g](data:text/plain,x)\n"
              "[ref]: README.md\n```\n[rusak](tidak-ada.md)\n```\n`[kode](tidak-ada.md)`\n")
        errs = self.run_check({"index.MD": md, "file spasi.md": "x\n"})
        self.assertEqual(errs, [])

    def test_tautan_rusak_dan_keluar_root(self):
        errs = self.run_check({"index.markdown": "[a](tidak-ada.md) [b](../luar.md) [c][hilang]\n"})
        self.assertTrue(any("rusak" in e for e in errs))
        self.assertTrue(any("keluar repo" in e for e in errs))
        self.assertTrue(any("reference" in e for e in errs))


if __name__ == "__main__":
    unittest.main()
