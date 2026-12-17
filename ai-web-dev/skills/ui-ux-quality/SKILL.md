---
name: ui-ux-quality
description: "Rancang UI dan UX web yang tidak generik: pilih palet, tipografi, layout, dan komponen dengan alasan yang jelas. Pakai saat merancang halaman baru, merombak tampilan, atau menilai desain yang terasa datar dan templated."
---

# UI/UX Quality

Diadaptasi dari skill lokal Yudhis: ui-ux-pro-max, design, design-system, ui-styling, brand, banner-design, slides, frontend-design, web-design-guidelines, react-best-practices, impeccable. Disederhanakan dan ditulis ulang, bukan disalin mentah.

## Prinsip

1. Satu ide visual per halaman. Bila halaman tidak punya satu hal yang menonjol, potong sampai ketemu.
2. Pilih dari referensi nyata, bukan dari kepala. Ambil satu situs referensi yang sudah terbukti bagus, tiru strukturnya, ubah palet dan brandingnya.
3. Kontras dulu, dekorasi belakangan. Bila teks sulit dibaca tanpa dekorasi, perbaiki tipografi dan spasi dulu.
4. Setiap warna, font, dan jarak punya alasan. Alasan yang sah: hierarki, keterbacaan, atau identitas brand. Alasan yang tidak sah: karena terlihat modern.

## Langkah

### 1. Tentukan fondasi

- Satu warna utama, satu warna aksen, satu warna netral gelap, satu warna netral terang.
- Dua font saja: satu untuk judul, satu untuk isi. Pasangan aman: sans tegas untuk judul dan sans netral untuk isi, atau serif untuk judul dan sans untuk isi.
- Skala spasi tetap: 4, 8, 16, 24, 32, 48, 64, 96 piksel.

### 2. Susun layout

- Lebar konten maksimal 1200 piksel untuk teks, 1280 untuk galeri.
- Satu kolom untuk alur baca, dua kolom hanya bila ada hubungan sejajar yang jelas.
- Hero berisi satu judul, satu kalimat penjelas, satu aksi utama. Tidak lebih.

### 3. Bangun komponen

- Tombol utama: satu gaya, dipakai konsisten di semua halaman.
- Kartu: satu gaya bayangan dan satu radius sudut untuk seluruh situs.
- Form: label di atas input, pesan error di bawah input, fokus terlihat jelas lewat keyboard.
- Navigasi: maksimal 5 item utama, sisanya masuk ke footer atau menu sekunder.

### 4. Periksa responsif dan aksesibilitas

- Lebar 360 piksel: tidak ada scroll horizontal, teks tidak terpotong.
- Lebar 768 piksel: layout menumpuk dengan rapi, navigasi berubah jadi menu.
- Kontras teks dan latar minimal 4.5 banding 1 untuk teks isi.
- Semua aksi bisa dipakai dengan keyboard saja.

### 5. Tinjau sebelum selesai

- Bandingkan dengan situs referensi. Bila tampilannya bisa tertukar dengan template gratis, ulangi langkah 1 dan 2.
- Jalankan skill anti-slop-frontend untuk membersihkan sisa ciri generik.

## Contoh input ke output

Input:

```text
Rancang ulang beranda toko kopi. Target: pengunjung yang mau pesan
online. Satu aksi utama: pesan sekarang.
```

Output yang diharapkan:

- Palet: coklat tua `#2B1D14` sebagai warna utama, krem `#F5EFE6` sebagai latar, oranye bata `#C05621` sebagai aksen untuk tombol pesan.
- Tipografi: judul memakai serif tebal, isi memakai sans netral.
- Layout: hero satu kolom dengan judul, satu kalimat, tombol Pesan Sekarang. Di bawahnya tiga kartu menu unggulan, lalu bagian cara pesan tiga langkah, lalu footer.
- Satu gaya tombol dan satu gaya kartu dipakai di semua bagian.
- Catatan periksa: kontras tombol aksen terhadap latar krem lolos 4.5 banding 1, layout 360 piksel tanpa scroll horizontal.
