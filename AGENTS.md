# AGENTS.md — skripsi_yayuk

## Status terbukti

Placeholder publik sejak 2023-10-03; belum ada naskah, kode, manifest, atau
stack yang terbukti. Jangan mengarang tujuan/topik/stack/perintah run.
Keputusan tujuan/status/visibility ada di pemilik (issue #3).

## Aturan

- Satu penulis untuk commit/push; pemeriksa lain baca-saja.
- Setiap temuan issue wajib bukti: file/baris, output perintah, atau hash commit.
- Repo ini publik: jangan commit data pribadi/responden, NIM, tanda tangan,
  dokumen kampus internal, secret/token, kunci privat, atau dump database.
- Secret tidak pernah dicetak/di-commit; `.env*` (kecuali `.env.example`),
  `*.pem`, `*.key`, `*.p12`, `id_rsa*`, `.npmrc` di-ignore.
- Jangan jalankan kode tak tepercaya tanpa sandbox.
- Perintah yang terbukti: `python3 scripts/check-repo.py`.
- Bila naskah/kode pertama masuk: perbarui README (tujuan, status, cara
  menjalankan yang terbukti), sesuaikan `.gitignore` dengan format/stack
  nyata, ganti CI placeholder dengan pemeriksaan/build/test nyata, dan
  sepakati struktur folder serta pemisahan data mentah (issue #8).
