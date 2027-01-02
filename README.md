# skripsi_yayuk

Status: **placeholder**. Repo publik ini dibuat 2023-10-03 dan sampai audit
2026-12-28 belum berisi naskah skripsi, kode aplikasi, atau manifest stack
apa pun — hanya berkas identitas/tata kelola dan pemeriksa repo. Tujuan,
topik, dan status akhir skripsi belum tertulis di repo, jadi tidak dikarang
di sini; keputusan lanjut/arsip/privat ada di
[issue #3](https://github.com/ikimukti/skripsi_yayuk/issues/3).

## Isi repo

- `LICENSE` — MIT (lihat bagian Lisensi).
- `AGENTS.md`, `CONTRIBUTING.md`, `SECURITY.md`, `CODE_OF_CONDUCT.md` —
  tata kelola, aturan perilaku, dan batas data.
- `.github/ISSUE_TEMPLATE/` — template laporan bug, usulan fitur, dan audit.
- `scripts/check-repo.py` — pemeriksa kelengkapan repo (bukan build/test
  aplikasi, karena belum ada aplikasi).
- `.woodpecker.yaml` — CI menjalankan pemeriksa di atas.

## Menjalankan pemeriksaan

```sh
python3 scripts/check-repo.py
```

Perintah ini terbukti jalan pada audit 2026-12-28. Belum ada perintah
build/run aplikasi yang terbukti, karena belum ada kode.

## Batas data

Jangan commit data pribadi/responden, NIM, tanda tangan, dokumen kampus
internal, secret/token, atau dump database ke repo publik ini. Lihat
`AGENTS.md` dan `SECURITY.md`.

## Lisensi

MIT, Copyright (c) 2023 ikimukti. Lihat [LICENSE](LICENSE).

Struktur dokumen yang disiapkan: lihat [docs/STRUKTUR.md](docs/STRUKTUR.md).
