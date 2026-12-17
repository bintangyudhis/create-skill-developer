---
name: test-deploy
description: "Uji, periksa checklist rilis, dan deploy proyek web ke Vercel: tes unit, build, checklist performa SEO aksesibilitas, dan deploy. Pakai saat kode selesai dan rilis sudah dekat."
---

# Tes ke Deploy

## Kapan dipakai

Fitur selesai ditulis. Rilis ke produksi sudah dekat. Skill ini menutup alur dari kode ke deploy.

## Langkah

### 1. Tes lokal

- Jalankan tes unit: `npm test`. Semua tes harus lolos sebelum lanjut.
- Jalankan build produksi: `npm run build`. Build harus lolos tanpa error dan tanpa peringatan yang diabaikan.
- Jalankan lint: `npm run lint`. Perbaiki semua error. Peringatan dicatat bila tidak bisa diperbaiki.

### 2. Checklist rilis

- Isi `templates/checklist.md`. Tiap butir dijawab lolos, gagal, atau tidak berlaku dengan alasan.
- Butir gagal menghentikan rilis. Tidak ada rilis dengan butir gagal yang disembunyikan.
- Periksa performa: gambar dioptimasi, tidak ada font eksternal yang memblokir render, bundle tidak memuat pustaka yang tidak dipakai.

### 3. Deploy ke Vercel

- Pasang Vercel CLI bila belum ada: `npm i -g vercel`.
- Hubungkan proyek: `vercel link`. Ikuti prompt, pilih scope dan nama proyek.
- Deploy pratinjau: `vercel`. Periksa URL pratinjau di browser.
- Deploy produksi: `vercel --prod`. Hanya setelah pratinjau diperiksa dan checklist lolos.
- Catat URL produksi dan commit yang di-deploy di catatan rilis.

### 4. Verifikasi produksi

- Buka URL produksi. Periksa halaman utama dan satu halaman transaksi sampai selesai.
- Periksa header keamanan dan status 200 di halaman utama.
- Bila ada yang rusak, rollback lewat dasbor Vercel ke deployment sebelumnya, lalu perbaiki di cabang baru.

## Contoh input ke output

Input:

```text
Fitur checkout selesai. Tes 42 lolos, build lolos. Deploy ke produksi.
```

Output yang diharapkan:

- Checklist rilis terisi lengkap, semua butir lolos atau tidak berlaku dengan alasan.
- URL pratinjau diperiksa, alur checkout diuji sampai selesai.
- Deploy produksi selesai, URL produksi dan commit tercatat.
- Verifikasi produksi: halaman utama 200, checkout selesai tanpa error.
