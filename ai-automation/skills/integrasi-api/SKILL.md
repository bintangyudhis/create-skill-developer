---
name: integrasi-api
description: "Menyambung dua layanan lewat API resmi: auth yang aman, retry dengan jeda membesar, kunci idempotensi, dan pencatatan error. Pakai saat pengguna minta dua aplikasi bertukar data, sinkronisasi, atau webhook antar layanan."
---

# Integrasi API

Sumber: `psf/requests` (Apache-2.0, commit `76dfda3dbbe3`), `encode/httpx` (BSD-3-Clause, commit `e347fb5e93b9`), `jd/tenacity` (Apache-2.0, commit `72a0d432ffbd`). Detail skor ada di `CURATION.md`. Contoh klien di repo ini ditulis dengan pustaka standar Python agar bisa dijalankan tanpa dependensi tambahan.

## 1. Baca dokumentasi resmi sebelum menulis kode

Catat empat hal dari dokumentasi: alamat dasar API, cara auth, batas pemakaian per menit, dan bentuk error. Bila dokumentasi tidak menjelaskan salah satunya, jangan mengarang, tanyakan ke penyedia atau uji dengan satu request kecil dan catat hasilnya. Integrasi yang dibangun dari tebakan akan rusak saat layanan mengubah responsnya.

## 2. Auth aman

Kunci API dan token dibaca dari environment variable, tidak pernah ditulis di kode, di log, atau di commit. Bila layanan mendukung OAuth, pakai OAuth. Bila hanya mendukung API key, kirim lewat header, bukan lewat parameter URL, karena URL tercatat di log server. Rotasi kunci yang bocor segera dan anggap semua data yang memakai kunci itu sudah terekspos.

## 3. Retry dengan jeda membesar

Request yang gagal karena 429 atau 5xx dicoba lagi maksimal tiga kali dengan jeda 1, 2, lalu 4 detik. Error 4xx selain 429 tidak dicoba lagi karena mengulang request yang sama akan gagal dengan cara yang sama. Pola ini ada di contoh nyata `examples/integrasi-api/client.py`, yang dites melawan server tiruan lokal yang sengaja gagal sekali lalu berhasil. Hasil tesnya ada di `TESTED.md`. Untuk kode produksi, pola yang sama tersedia di pustaka Tenacity.

## 4. Idempotensi untuk aksi yang tidak boleh ganda

Setiap request yang mengubah data, misalnya membuat order atau pembayaran, dikirim dengan kunci idempotensi yang unik per aksi, misalnya UUID yang dibuat sekali lalu dipakai ulang di tiap retry. Server yang mendukung akan mengembalikan hasil yang sama untuk kunci yang sama tanpa membuat data ganda. Contoh di repo ini mengirim header `Idempotency-Key` dan server tiruannya membuktikan pengiriman ulang dengan kunci sama hanya membuat satu order.

## 5. Validasi respons sebelum dipakai

Periksa status HTTP, periksa field yang dibutuhkan memang ada, dan tolak respons yang bentuknya tidak sesuai harapan dengan pesan error yang jelas. Jangan memakai field yang tidak ada lalu mengarang nilai pengganti. Catat tiap error dengan waktu, endpoint, status, dan kunci idempotensi bila ada, agar mudah dilacak saat layanan tujuan mengeluh.

## 6. Batas alat

Contoh klien di repo ini memakai pustaka standar Python dan teruji jalan melawan server tiruan lokal. Panggilan ke API publik JSONPlaceholder teruji jalan tanpa kunci. `requests`, `httpx`, dan Tenacity masih `untested` di VM ini karena belum dipasang sebagai dependensi contoh, tetapi ketiganya terverifikasi ada, aktif, dan berlisensi jelas lewat API GitHub.
