---
name: clone-report
description: "Tulis laporan hasil kloning yang jujur: checklist perbandingan visual, bagian yang cocok, bagian yang belum cocok, dan dasar izin referensi. Pakai setiap kali pekerjaan kloning selesai atau berhenti, sebelum hasil diserahkan."
---

# Laporan Hasil Kloning

## Prinsip

Laporan yang jujur lebih berguna daripada laporan yang manis. Tulis yang cocok dan yang belum cocok dengan angka. Jangan menulis "sudah sama persis" tanpa bukti diff.

## 1. Tulis dasar izin dulu

Isi bagian izin di `templates/clone-report.md`: URL referensi, pemilik, dan dasar izin (milik sendiri atau lisensi terbuka beserta tautannya). Tanpa bagian ini, laporan tidak lengkap.

## 2. Isi checklist perbandingan visual

Salin `templates/visual-comparison-checklist.md` untuk tiap halaman. Periksa tiap baris di lebar desktop 1280 dan mobile 360 piksel:

- Header dan navigasi
- Hero dan judul
- Grid dan kartu
- Tombol dan form
- Footer
- Warna, font, spasi, radius
- Responsif mobile

Tiap baris punya tiga status: cocok, belum cocok, atau tidak ada di referensi. Baris yang belum cocok wajib disertai angka selisih dari skill `visual-verification`.

## 3. Lampirkan angka diff

Tulis untuk tiap pasangan screenshot: persen selisih piksel, PSNR bila ada, dan nama berkas diff. Contoh angka nyata dari repo ini: gambar identik 0.00 persen, satu kartu berubah warna 7.25 persen, dua frame testsrc berbeda 12.67 persen dengan PSNR rata-rata 20.45 dB.

## 4. Tulis penggantian identitas

Daftar semua yang diganti dari referensi: nama merek jadi nama fiktif, logo diganti placeholder, gambar diganti aset sendiri, font berbayar diganti font sistem atau font terbuka. Bila tidak ada yang diganti karena referensi memang milik sendiri, tulis itu apa adanya.

## 5. Tulis batas dan pekerjaan lanjut

Tulis apa yang belum dites, apa yang belum cocok, dan apa langkah berikutnya. Contoh: tangkapan layar browser nyata belum dilakukan, atau komponen mobile belum diperiksa. Jangan menunda bagian ini ke laporan berikut.

## 6. Periksa laporan sebelum diserahkan

- Dasar izin terisi.
- Semua angka diff ada dan cocok dengan berkas diff.
- Tidak ada klaim tanpa bukti.
- Tidak ada aset berhak cipta di lampiran.
- Template terisi penuh, bukan setengah.

## Contoh input ke output nyata

Input: hasil kloning situs latihan `examples/practice-site/` di repo ini.

Output: laporan berisi referensi situs latihan milik sendiri, token hasil ekstraksi (`examples/tokens/tokens.json`), angka diff dari `examples/before-after.md`, dan catatan bahwa tangkapan layar browser nyata untested di VM ini. Contoh laporan terisi sebagian ada di `templates/clone-report.md`.

## Yang tidak boleh dilakukan skill ini

- Menulis laporan tanpa angka diff.
- Menyembunyikan bagian yang belum cocok.
- Mengaku sudah lolos verifikasi browser bila belum dilakukan.
