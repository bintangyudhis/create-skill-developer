---
name: ikon-open-source
description: Pakai skill ini saat memilih, memakai, atau menyesuaikan ikon di antarmuka, atau saat ikon di satu halaman terlihat tidak konsisten ukurannya, ketebalannya, atau gayanya. Mencakup Lucide, Tabler, Heroicons, dan set open source terverifikasi lain, plus aturan konsistensi ukuran dan ketebalan.
---

# Ikon open source

Satu halaman memakai satu set ikon. Jangan campur Lucide dengan Tabler dalam satu tampilan, karena ketebalan garis dan gaya ujungnya berbeda dan mata langsung menangkapnya.

## Langkah kerja

### 1. Pilih satu set untuk satu proyek

Pilihan yang terverifikasi di repo ini:

| Set | Lisensi | Cocok untuk |
|---|---|---|
| Lucide | ISC | Pilihan utama, gaya garis bersih, 1500 ikon lebih |
| Tabler | MIT | Butuh varian outline dan filled yang banyak |
| Heroicons | MIT | Proyek Tailwind, ikon UI standar |
| Font Awesome gratis | Ikon CC BY 4.0, font OFL 1.1 | Butuh ikon merek dan ikon solid |
| Iconoir | MIT | Alternatif ringan |

Unduh ikon sebagai SVG, jangan sebagai gambar PNG. SVG tajam di semua ukuran dan bisa diwarnai dengan CSS.

### 2. Contoh input ke output

Kebutuhan: tombol cari di navbar dan tombol beranda di sidebar, ukuran sama, ketebalan sama.

Input: ikon `search` dari Lucide dan ikon `home` dari Tabler. Keduanya SVG 24x24, garis 2 piksel, ujung membulat.

Hasil nyata ada di `examples/ikon-contoh/contoh-ikon.html`. Buka di browser. Kedua ikon tampil berdampingan dengan ukuran dan ketebalan yang sama, karena keduanya memakai `width="24"`, `height="24"`, dan `stroke-width="2"`.

Perintah yang dipakai untuk mengambil ikon asli:

```bash
curl -L https://raw.githubusercontent.com/lucide-icons/lucide/main/icons/search.svg -o search-lucide.svg
curl -L https://raw.githubusercontent.com/tabler/tabler-icons/main/icons/outline/home.svg -o home-tabler.svg
```

### 3. Samakan ukuran dan ketebalan

Aturan yang dipakai di repo ini:

- Ukuran baku: 24x24 untuk ikon UI, 16x16 untuk ikon di dalam teks, 32x32 atau lebih untuk ikon fitur.
- Ketebalan garis: 2 piksel untuk ukuran 24, 1.5 piksel untuk ukuran 16. Jangan memakai garis 1 piksel di ukuran 24, ikon akan terlihat tipis.
- Warna garis: `currentColor`, supaya ikon mengikuti warna teks di sekitarnya.
- Jarak: beri ruang kosong minimal 4 piksel di sekitar ikon, jangan menempelkan ikon ke teks.

Contoh CSS:

```css
.icon {
  width: 24px;
  height: 24px;
  stroke-width: 2;
  color: #1E293B;
}
```

### 4. Sesuaikan tanpa merusak lisensi

Kamu boleh mengubah warna, ukuran, dan ketebalan. Kamu boleh menggabungkan dua ikon menjadi satu bentuk baru. Bila memakai Font Awesome gratis, cantumkan atribusi karena ikonnya CC BY 4.0. Lucide, Tabler, Heroicons, dan Iconoir tidak menuntut atribusi, tapi mencantumkan sumber tetap disarankan.

### 5. Ikon merek, hati-hati

Ikon merek dari Simple Icons dan SVGL hanya untuk menyebut merek yang memang dipakai, misalnya ikon GitHub di tautan ke repo GitHub. Jangan memakai ikon merek untuk mengaku sebagai merek itu, dan jangan mengubah warna logo merek seenaknya. Merek dagang tetap milik pemiliknya.

## Larangan

- Jangan memakai ikon dari situs tanpa lisensi yang jelas.
- Jangan memakai ikon sebagai gambar raster hasil tangkapan layar. Selalu pakai SVG asli.
- Jangan mencampur gaya outline dan filled dalam satu kelompok tombol.
- Jangan memakai ikon yang maknanya tidak jelas bagi pengguna. Bila ragu, tambah label teks.
