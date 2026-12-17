---
name: prompt-gambar-konsisten
description: Pakai skill ini saat meminta gambar ke generator AI dan hasilnya harus konsisten antar gambar, atau saat hasil gambar terlihat acak, salah gaya, atau tidak sesuai brief. Mencakup penulisan prompt dengan gaya, palet, dan komposisi yang tetap, cara memeriksa hasil, dan cara memperbaiki prompt yang gagal.
---

# Prompt gambar konsisten

Tujuan skill ini: satu set gambar yang terlihat dibuat oleh satu orang, bukan sepuluh orang. Kuncinya bukan prompt yang panjang, tapi empat unsur yang sama di setiap prompt: subjek, gaya, palet, dan komposisi.

## Langkah kerja

### 1. Tulis brief satu kalimat sebelum prompt

Tulis dulu apa gambar itu untuk dan di mana ia tampil. Contoh: "Ilustrasi hero untuk landing page kursus bahasa Inggris, tampil di layar lebar, berdampingan dengan judul".

Bila brief tidak jelas, gambar akan bagus tapi tidak terpakai.

### 2. Susun prompt dari empat unsur tetap

Urutan yang dipakai di repo ini:

1. Subjek: apa yang terlihat, apa yang dilakukan, suasana apa.
2. Gaya: flat illustration, foto produk studio, cat air, piksel art, atau 3D clay. Pilih satu dan pakai di semua gambar satu set.
3. Palet: sebut tiga sampai lima kode warna heksadesimal. Jangan tulis "warna hangat" saja, karena tiap generator menafsirkan hangat dengan cara berbeda.
4. Komposisi: posisi subjek, arah cahaya, latar, rasio aspek.

### 3. Contoh input ke output

Brief: ikon kategori untuk aplikasi keuangan, gaya flat, palet biru dan putih.

Prompt yang gagal:

```
ikon dompet yang bagus, modern, keren
```

Masalahnya: tidak ada gaya yang tetap, tidak ada palet, tidak ada komposisi. Tiap hasil akan berbeda.

Prompt yang diperbaiki:

```
Flat vector icon of a wallet, front view, centered, solid shapes, no outline, no text, colors #2563EB and #FFFFFF only, plain #EFF6FF background, square 1 to 1
```

Hasil yang diharapkan: satu ikon dompet, bentuk padat, dua warna saja, latar biru sangat muda, siap dipakai berdampingan dengan ikon lain dari set yang sama.

### 4. Periksa hasil sebelum dipakai

Jalankan checklist ini pada tiap gambar, jangan hanya melihat sekilas:

- Subjek benar dan tidak ada bagian tubuh atau objek yang cacat.
- Teks di dalam gambar benar ejaannya. Generator sering salah mengeja. Bila ada teks yang salah, jangan dipakai.
- Palet sesuai dengan kode warna yang diminta. Bandingkan dengan eyedropper, jangan dengan mata saja.
- Latar konsisten dengan gambar lain dalam satu set.
- Tidak ada watermark dan tidak ada logo merek yang tidak diminta.
- Resolusi cukup untuk tempat tampilnya. Gambar hero butuh lebar minimal 1600 piksel, gambar kartu butuh lebar minimal 800 piksel.

Bila satu saja gagal, perbaiki promptnya, jangan menambal gambarnya.

### 5. Perbaiki prompt yang gagal, satu unsur sekali

Jangan mengubah semua unsur sekaligus. Bila gaya sudah benar tapi palet meleset, ubah hanya bagian palet. Bila subjek benar tapi komposisi salah, ubah hanya bagian komposisi. Catat prompt yang akhirnya berhasil dan pakai sebagai templat untuk gambar berikutnya.

Contoh perbaikan bertahap:

- Percobaan 1: "flat illustration of a cat" menghasilkan kucing realistis. Gaya tidak ditaati.
- Percobaan 2: tambah "solid shapes, no gradients, no shadows". Kucing jadi flat, tapi warnanya acak.
- Percobaan 3: tambah "colors #F97316, #FFF7ED, #1F2937 only". Hasil konsisten dan siap dipakai.

### 6. Simpan templat prompt per proyek

Simpan satu templat di proyekmu dengan empat unsur tetap yang sudah teruji. Tiap gambar baru hanya mengganti bagian subjek. Contoh templat:

```
Flat vector illustration, solid shapes, no gradients, no text, colors #2563EB, #DBEAFE, #1E293B, #FFFFFF, soft daylight from the left, centered subject, plain background, 16 to 9
```

## Larangan

- Jangan meminta logo merek, karakter berhak cipta, atau gaya seniman yang masih hidup.
- Jangan meminta teks panjang di dalam gambar. Teks dibuat di HTML atau di editor desain, bukan di generator.
- Jangan memakai gambar hasil generate untuk mengaku sebagai foto asli atau bukti kejadian nyata.
- Jangan memakai gambar tanpa memeriksa lisensi dan syarat layanan generator yang kamu pakai. Gambar hasil generate bukan aset berlisensi terbuka.
