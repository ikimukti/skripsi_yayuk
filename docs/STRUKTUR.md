# Struktur dokumen skripsi (persiapan, menunggu keputusan tujuan)

Status: repo placeholder publik, belum ada naskah/kode. Dokumen ini
menyiapkan struktur aman sebelum naskah masuk; format sumber utama
(Markdown/LaTeX vs Word), gaya sitasi, dan topik tetap keputusan
pemilik (issue #3), tidak dikarang di sini.

## Folder yang disiapkan

- `naskah/` — sumber naskah per bab (format mengikuti keputusan pemilik).
- `referensi/` — daftar pustaka/catatan sitasi (bukan PDF berhak cipta
  kecuali lisensinya mengizinkan redistribusi).
- `docs/` — catatan struktur/proses seperti berkas ini.

## Aturan yang berlaku mulai sekarang

- Data mentah responden (nama, NIM, jawaban mentah, tanda tangan,
  dokumen kampus internal) TIDAK masuk repo publik ini; simpan di
  penyimpanan privat terpisah dan hanya hasil agregat/anonim yang
  boleh dikutip naskah.
- Berkas biner besar (Word/PDF/gambar) ditandai `binary` di
  `.gitattributes`; Git LFS hanya dipasang bila pemilik memutuskan
  biner besar memang harus ter-versioning, karena LFS mengubah cara
  clone dan kuota.
- Sitasi: satu gaya konsisten pilihan pemilik/pembimbing, dicatat di
  sini begitu diputuskan; sampai saat itu jangan mencampur gaya.
- Pemeriksaan repo: `python3 scripts/check-repo.py` dan self-test-nya
  `python3 -m unittest discover -s scripts -p 'test_*.py'`.
