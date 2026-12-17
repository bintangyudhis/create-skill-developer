---
name: screenshot-to-code
description: "Ubah screenshot jadi kode HTML, React, atau Tailwind. Baca layout, warna, dan tipografi dari gambar, lalu tulis kode yang menirunya. Pakai saat pengguna memberi screenshot dan minta dibuatkan kodenya. Hanya untuk screenshot milik sendiri, desain contoh buatan sendiri, atau referensi berlisensi terbuka. Jangan pakai untuk meniru branding atau aset berhak cipta."
---

# Screenshot jadi Kode

## Batas etika

Skill ini hanya dipakai untuk screenshot milik sendiri, desain contoh buatan sendiri, atau referensi berlisensi terbuka. Jangan meniru logo, gambar, font berbayar, atau teks merek dari screenshot orang lain. Bila screenshot memuat merek, ganti dengan nama dan teks fiktif. Lihat `SCOPE-AND-ETHICS.md` di repo ai-clone-ui.

## 1. Periksa screenshot dulu

Sebelum menulis kode, jawab lima hal dari gambar:

- Layout: header, hero, grid, sidebar, footer. Urutan dari atas ke bawah.
- Lebar konten: penuh, sempit di tengah, atau dua kolom.
- Warna: latar, permukaan kartu, teks, teks redup, warna utama tombol.
- Tipografi: judul serif atau sans, ukuran judul relatif terhadap teks isi.
- Komponen: tombol, kartu, form, tabel, badge. Hitung jumlah tiap jenis.

Bila gambar buram atau terpotong, minta screenshot baru. Jangan menebak bagian yang tidak terlihat.

## 2. Tulis token dulu, komponen kemudian

Tulis token di satu tempat sebelum komponen apa pun. Contoh token dari situs latihan repo ini:

```css
:root {
  --color-bg: #faf6f0;
  --color-surface: #ffffff;
  --color-text: #221a14;
  --color-muted: #6f6259;
  --color-primary: #8a4b23;
  --color-border: #e3d9cd;
  --radius-card: 12px;
  --radius-button: 999px;
}
```

Komponen dilarang memakai nilai warna atau radius mentah di luar token.

## 3. Bangun dari luar ke dalam

Urutan: kerangka halaman, header dan footer, hero, lalu kartu dan komponen kecil. Satu bagian selesai dan diperiksa dulu sebelum lanjut ke bagian berikut. Teks diisi dari screenshot apa adanya, bukan dikarang. Bila teks di screenshot tidak terbaca, tulis penanda `[teks tidak terbaca]` dan tanya pengguna.

## 4. Samakan dengan Tailwind bila diminta

Petakan token ke class Tailwind. Contoh: latar `#faf6f0` jadi `bg-[#faf6f0]` atau token di konfigurasi Tailwind. Radius 12px jadi `rounded-xl`. Tombol pil jadi `rounded-full`. Grid tiga kartu jadi `grid grid-cols-3 gap-4`.

## 5. Periksa hasil dengan skill visual-verification

Tangkap layar hasil kode di lebar yang sama dengan screenshot asli, lalu bandingkan. Selisih di atas 5 persen berarti ada layout yang belum cocok. Catat yang cocok dan yang belum di laporan kloning.

## Alat otomatis

Tool open source `abi/screenshot-to-code` (MIT, 81763 stars, commit `f2e5bbdd1dd5`) mengubah screenshot jadi kode HTML, Tailwind, React, atau Vue dengan model AI. Butuh kunci API model. Cara pakai ada di README repo tersebut. Hasil tool wajib diperiksa manual: tool sering salah menebak warna dan spasi. Di VM ini tool tersebut untested karena tidak ada kunci API, lihat `TESTED.md`.

## Contoh input ke output nyata

Input: screenshot situs latihan `examples/practice-site/index.html` di repo ini, lebar 800 piksel.

Pembacaan: header putih dengan brand di kiri, nav di kanan, tombol pil cokelat. Hero di tengah dengan judul serif besar dan dua tombol. Grid tiga kartu putih dengan radius dan bayangan tipis. Footer dengan garis atas.

Output: berkas `examples/practice-site/index.html` dan `examples/practice-site/styles.css` di repo ini. Token hasil ekstraksi ada di `examples/tokens/tokens.json`: 7 token warna, 5 token spacing, 2 token font, 2 token radius, 1 token shadow. Perbandingan gambar hasil generate dengan satu kartu berubah warna memberi 7.25 persen selisih, lihat `examples/before-after.md`.

## Yang tidak boleh dilakukan skill ini

- Menebak teks atau angka yang tidak terbaca di screenshot.
- Menyalin gambar dari screenshot ke hasil kode.
- Mengaku hasil kloning sama persis tanpa bukti diff.
