---
name: prd-to-design
description: "Ubah PRD menjadi wireframe lalu desain halaman: peta halaman, alur pengguna, dan spesifikasi komponen. Pakai saat PRD sudah ditulis dan desain belum dimulai."
---

# PRD ke Desain

## Kapan dipakai

PRD sudah ada dan disetujui. Desain belum dibuat. Skill ini menjembatani keduanya.

## Langkah

### 1. Pecah PRD jadi halaman

- Baca PRD, daftar semua halaman yang disebut.
- Untuk tiap halaman tulis satu kalimat tujuannya. Bila tujuannya tidak jelas, tanyakan ke pemilik produk sebelum lanjut.
- Buang halaman yang tidak melayani tujuan utama produk.

### 2. Gambar alur pengguna

- Untuk tiap tugas utama pengguna, tulis langkahnya sebagai daftar bernomor.
- Tandai langkah yang butuh keputusan pengguna dan langkah yang bisa otomatis.
- Alur yang lebih dari 5 langkah untuk tugas sederhana harus dipangkas.

### 3. Buat wireframe

- Satu halaman, satu wireframe. Kotak dan label saja, tanpa warna dan tanpa teks final.
- Tiap wireframe berisi: judul halaman, aksi utama, konten utama, dan navigasi.
- Tulis catatan di samping tiap bagian: dari mana datanya dan apa yang terjadi saat diklik.

### 4. Naikkan ke desain

- Terapkan skill ui-ux-quality pada wireframe: palet, tipografi, spasi, komponen.
- Isi teks final, bukan lorem ipsum. Teks final berasal dari PRD atau ditulis pemilik produk.
- Sertakan status kosong dan status error untuk tiap daftar dan form.

### 5. Serahkan ke pengembang

- Tiap halaman disertai: wireframe, desain final, daftar komponen yang dipakai, dan catatan perilaku.
- Komponen yang sudah ada di design system dipakai ulang. Komponen baru dicatat agar masuk design system.

## Contoh input ke output

Input: PRD toko kopi dengan 3 halaman: Beranda, Menu, Checkout. Tugas utama: pesan kopi untuk diambil sendiri.

Output yang diharapkan:

- Peta halaman: Beranda (tujuan: meyakinkan dan mengarah ke menu), Menu (tujuan: memilih kopi), Checkout (tujuan: bayar dan pilih jam ambil).
- Alur pesan: buka Menu, pilih kopi, pilih ukuran, tambah ke keranjang, buka Checkout, pilih jam ambil, bayar. 7 langkah, dipangkas jadi 5 dengan ukuran default dan jam ambil default.
- Wireframe tiap halaman dengan catatan data dan perilaku klik.
- Desain final memakai skill ui-ux-quality, termasuk status keranjang kosong dan status pembayaran gagal.
