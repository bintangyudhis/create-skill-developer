---
name: visual-verification
description: "Verifikasi visual hasil kloning dengan diff screenshot sebelum dan sesudah. Bandingkan layout secara objektif dengan angka persen selisih dan PSNR, bukan dengan perasaan. Pakai setiap kali hasil kloning diklaim selesai, sebelum laporan ditulis."
---

# Verifikasi Visual

## Prinsip

Klaim "sudah sama" wajib dibuktikan dengan angka. Dua alat independen yang sepakat lebih dipercaya daripada satu alat. Di repo ini, skrip PIL dan pixelmatch dipakai berpasangan.

## 1. Siapkan pasangan screenshot

- Lebar sama, tinggi sama, perangkat sama.
- Scroll ke posisi yang sama.
- Matikan animasi dan konten acak (tanggal, iklan, angka acak) sebelum tangkap layar.
- Simpan sebagai PNG dengan nama `sebelum.png` dan `sesudah.png`.

Bila ukuran beda, tes berhenti. Jangan memaksa banding gambar beda ukuran.

## 2. Bandingkan dengan skrip repo ini

Skrip `examples/scripts/compare-images.py` memakai Pillow dan menulis berkas diff dengan piksel berbeda ditandai merah:

```bash
python3 examples/scripts/compare-images.py sebelum.png sesudah.png diff.png
```

Hasil nyata di VM ini pada gambar uji 800x600:

- Gambar identik: 0 piksel berbeda, 0.00 persen selisih, rata-rata selisih absolut 0.00.
- Satu kartu berubah warna: 34821 piksel berbeda dari 480000, 7.25 persen selisih, rata-rata selisih absolut per kanal 12.50.

## 3. Bandingkan dengan pixelmatch

pixelmatch (ISC, 7048 stars, commit `40558aa7a835`) adalah pustaka JavaScript perbandingan gambar per piksel:

```bash
npm install pixelmatch pngjs
node run.mjs
```

Hasil nyata di VM ini: pixelmatch 8.0.0 memberi 34821 piksel berbeda, 7.25 persen, sama persis dengan skrip PIL. Gambar identik memberi 0. Bila dua alat memberi angka jauh berbeda, periksa ambang dan format gambar sebelum percaya salah satunya.

## 4. Ukur PSNR dengan FFmpeg

PSNR mengukur selisih dalam desibel. Nilai tinggi berarti gambar makin mirip. Perintah:

```bash
ffmpeg -i sebelum.png -i sesudah.png -filter_complex psnr -f null -
```

Hasil nyata di VM ini pada dua frame testsrc berbeda: PSNR rata-rata 20.45 dB (r 19.86, g 22.41, b 19.60), dan skrip PIL memberi 12.67 persen selisih pada pasangan yang sama. PSNR di bawah 30 dB pada pasangan yang seharusnya mirip berarti ada perbedaan besar.

## 5. Ambang keputusan

| Selisih piksel | Arti | Tindakan |
|---|---|---|
| 0 sampai 1 persen | Sama untuk praktis | Lolos, catat angkanya |
| 1 sampai 5 persen | Beda kecil, mungkin anti-alias atau teks | Periksa diff, putuskan per area |
| Di atas 5 persen | Layout belum cocok | Perbaiki, lalu bandingkan ulang |

Ambang di atas berlaku untuk pasangan gambar yang seharusnya identik. Bila referensi dan hasil memang beda konten (misal teks fiktif pengganti merek), selisih akan lebih besar dan harus dijelaskan per area di laporan, bukan disembunyikan.

## 6. Periksa diff secara visual

Buka berkas diff dan lihat di mana warna merah berkumpul. Merah merata di seluruh gambar berarti geser layout atau skala salah. Merah di satu komponen berarti komponen itu yang belum cocok. Tulis temuan per area di `templates/visual-comparison-checklist.md`.

## Alat lain

- Storybook (MIT, 91936 stars, commit `c2f5739fdc8f`): tes visual komponen terpisah.
- Argos (MIT, 678 stars, commit `69273bb90087`): platform visual testing open source. Repo kecil tapi aktif. Belum diuji di VM ini.

## Contoh input ke output nyata

Input: dua gambar uji 800x600 di `TESTED.md`, satu identik dan satu dengan kartu tengah berubah warna.

Output: angka di langkah 2 dan 3 di atas, plus berkas diff. Semua angka tercatat di `examples/before-after.md`.

## Yang tidak boleh dilakukan skill ini

- Mengklaim lolos tanpa angka.
- Memotong gambar supaya selisih mengecil.
- Membandingkan gambar beda ukuran atau beda lebar layar.
