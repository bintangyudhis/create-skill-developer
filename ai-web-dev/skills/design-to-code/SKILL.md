---
name: design-to-code
description: "Ubah desain final menjadi kode React dan Tailwind yang rapi: komponen, token, dan struktur file yang konsisten. Pakai saat desain sudah final dan implementasi dimulai."
---

# Desain ke Kode

## Kapan dipakai

Desain final sudah disetujui. Implementasi memakai React dan Tailwind. Bila stack lain, sesuaikan nama komponen dan pola state, prinsipnya sama.

## Langkah

### 1. Siapkan token

- Tulis token di satu tempat, contoh `src/lib/tokens.ts` atau file CSS dengan variabel.
- Token wajib: warna utama, aksen, netral terang dan gelap, radius, skala spasi, dua keluarga font.
- Komponen dilarang memakai nilai warna atau spasi mentah di luar token.

### 2. Petakan komponen

- Daftar semua komponen dari desain. Tandai mana yang sudah ada di codebase dan mana yang baru.
- Komponen baru dibuat generik: menerima `children` dan `className`, bukan teks yang dikode keras.
- Satu komponen, satu file, satu tanggung jawab.

### 3. Bangun per halaman

- Satu halaman, satu commit. Urutan: layout dan navigasi dulu, lalu konten, lalu interaksi.
- Teks diambil dari PRD atau desain final, bukan dikarang saat menulis kode.
- Status loading, kosong, dan error ditulis bersama komponennya, bukan ditunda.

### 4. Jaga kualitas

- TypeScript strict: tanpa `any` tanpa alasan tertulis di komentar.
- Aksesibilitas: tombol memakai elemen `button`, form memakai `label`, gambar memakai `alt` yang bermakna.
- Tidak ada nilai ajaib: angka layout berasal dari token atau konstanta bernama.

### 5. Periksa hasil

- Jalankan `npm run build`. Build harus lolos tanpa error.
- Bandingkan hasil render dengan desain di lebar 360, 768, dan 1280 piksel.
- Jalankan skill anti-slop-frontend pada hasil render sebelum diserahkan.

## Contoh input ke output

Input:

```text
Desain beranda toko kopi: hero satu kolom, tiga kartu menu, bagian cara
pesan tiga langkah. Token sudah ada di src/lib/tokens.ts.
```

Output yang diharapkan:

- Komponen: `Hero`, `MenuCard`, `OrderSteps`, `Button`, `Section`.
- File per komponen di `src/components/`, halaman di `src/app/page.tsx`.
- Build lolos, render di 360, 768, dan 1280 piksel cocok dengan desain.
- Status keranjang kosong dan error muat menu sudah ditulis.
