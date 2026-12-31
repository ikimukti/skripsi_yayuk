# Berkontribusi — skripsi_yayuk

Repo ini masih placeholder: belum ada naskah/kode dan tujuan akhirnya
menunggu keputusan pemilik (issue #3). Usulan tetap boleh lewat issue.

## Menulis issue

- Pakai template di `.github/ISSUE_TEMPLATE/` (bug, fitur, audit).
- Setiap klaim wajib bukti yang bisa dicek ulang: path file + nomor baris,
  potongan output perintah, hash commit, atau tautan issue/PR.
- Jangan cantumkan secret/token/data pribadi di issue; untuk temuan secret
  cukup sebut file/baris dan jenisnya, nilainya disamarkan.
- Temuan yang mekanismenya belum terbukti dilabeli "kandidat" dan sebutkan
  bukti apa yang masih kurang.

## Perubahan

- Satu penulis per perubahan; jelaskan file yang diubah dan bukti uji.
- Pemeriksaan yang terbukti saat ini: `python3 scripts/check-repo.py`.
- Jangan commit data responden/pribadi, dokumen kampus internal, atau
  berkas biner besar tanpa kesepakatan struktur (issue #8).
- Interaksi mengikuti `CODE_OF_CONDUCT.md`.
