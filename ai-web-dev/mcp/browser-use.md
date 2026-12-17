# MCP browser-use

Otomatisasi browser lewat agen dengan instruksi bahasa alami. Dipakai untuk tugas browser yang berulang, seperti mengisi form panjang atau memeriksa banyak halaman.

## Sumber terverifikasi

- Repo: https://github.com/browser-use/browser-use
- Lisensi: MIT
- Stars: 123301 (dicek 2026-12-12)
- Commit terpin: `b9e14693e63f`
- Update terakhir: 2026-12-12

## Pasang

Repo ini adalah pustaka Python, bukan satu perintah MCP siap pakai. Pasang sebagai pustaka dan jalankan server MCP-nya sesuai README repo:

```bash
pip install browser-use
```

Lalu ikuti petunjuk MCP di README repo tersebut. Versi yang dipakai harus dicatat di catatan proyek agar bisa diulang.

## Perintah yang bisa dipakai agen

- Buka situs dan jalankan tugas multi-langkah dengan instruksi bahasa alami
- Isi form dan ikuti alur yang panjang
- Kumpulkan data dari banyak halaman

## Batas

- Tugas browser yang memakai akun pribadi atau pembayaran harus dijalankan dengan pengawasan manusia, jangan dilepas penuh ke agen.
- browser-use butuh kunci API model. Kunci disimpan di variabel lingkungan, jangan di commit.
