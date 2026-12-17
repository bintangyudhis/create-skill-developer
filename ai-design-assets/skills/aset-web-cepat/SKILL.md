---
name: aset-web-cepat
description: Pakai skill ini saat memilih format gambar, mengecilkan ukuran aset, atau saat halaman terasa lambat karena aset berat. Mencakup format, ukuran, kompresi, dan cara memeriksa aset sebelum deploy.
---

# Aset web cepat

Aturan utama: kirim piksel sekecil mungkin yang masih terlihat bagus. Gambar hero 3 MB adalah bug, bukan konten.

## Langkah kerja

### 1. Pilih format dari jenis gambarnya

| Jenis gambar | Format yang dipakai |
|---|---|
| Foto | AVIF, bila tidak didukung WebP, terakhir JPEG |
| Grafis datar dan logo | SVG |
| Butuh transparansi | WebP atau PNG |
| Ikon | SVG, jangan PNG |
| Animasi pendek | WebP animasi atau video bisu, jangan GIF besar |

Jangan memakai PNG untuk foto. Jangan memakai JPEG untuk logo. Jangan memakai GIF untuk animasi di atas 1 MB.

### 2. Tentukan ukuran dari tempat tampilnya

Gambar tidak boleh lebih besar dari dua kali lebar tampilnya. Gambar kartu selebar 400 piksel cukup disimpan selebar 800 piksel. Gambar hero selebar 1200 piksel cukup disimpan selebar 1600 sampai 2000 piksel. Kelebihan piksel hanya menambah byte tanpa menambah ketajaman.

### 3. Contoh input ke output

Input: foto produk 4000x3000 piksel, 4,2 MB, format JPEG, tampil sebagai kartu selebar 400 piksel.

Perintah optimasi dengan sharp (lovell/sharp, Apache 2.0):

```js
import sharp from "sharp"

await sharp("produk.jpg")
  .resize(800)
  .webp({ quality: 80 })
  .toFile("produk-800.webp")
```

Hasil yang diharapkan: berkas WebP sekitar 60 sampai 120 KB, lebar 800 piksel, kualitas visual sama di ukuran kartu. Perintah di atas belum diuji jalan di VM ini, lihat TESTED.md. Bukti nyata yang teruji: konversi gambar uji 1200x800 dengan Pillow mengecilkan PNG 29.994 byte menjadi WebP 6.510 byte, turun 78 persen.

Perintah optimasi SVG dengan SVGO (svg/svgo, MIT):

```bash
npx svgo logo.svg -o logo.min.svg
```

### 4. Kompres tanpa alat berat

Bila tidak mau memasang apa pun, buka Squoosh (GoogleChromeLabs/squoosh, Apache 2.0) di browser, seret gambarnya, pilih WebP kualitas 80, unduh hasilnya. Cocok untuk satu sampai lima gambar. Untuk banyak gambar, pakai sharp.

### 5. Periksa aset sebelum deploy

Jalankan skrip di repo ini:

```bash
python3 examples/aset-contoh/cek-aset.py folder-asetmu
```

Skrip melaporkan format dan ukuran tiap berkas, dan memberi peringatan untuk berkas di atas 200 KB dan gambar raster yang lebarnya di atas 2000 piksel. Perbaiki yang diberi peringatan sebelum deploy.

### 6. Muat gambar dengan malas

Tambahkan `loading="lazy"` pada gambar di bawah lipatan, dan `decoding="async"`. Gambar hero di atas lipatan tetap dimuat biasa, dan beri `width` dan `height` supaya tata letak tidak bergeser saat gambar tiba.

```html
<img src="produk-800.webp" width="800" height="600" loading="lazy" decoding="async" alt="Produk">
```

## Larangan

- Jangan memakai gambar dari URL hotlink milik situs lain. Unduh, periksa lisensinya, simpan di server sendiri.
- Jangan memakai gambar tanpa atribut `alt` yang bermakna. Alt kosong hanya untuk gambar hiasan murni.
- Jangan mengorbankan kualitas sampai teks di dalam gambar tidak terbaca. Bila teks tidak terbaca, gambar itu bukan gambar, tapi teks yang harus ditulis di HTML.
