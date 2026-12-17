---
name: gerbang-kualitas-video
description: Gerbang kualitas wajib sebelum video apa pun dikirim. Melarang video polos statis, mengatur gerak, tipografi, desain suara, dan color grade, dan mewajibkan loop render lalu ekstrak frame lalu periksa visual lalu perbaiki lalu render ulang, ditutup checklist lulus atau gagal yang dilaporkan apa adanya. Pakai di akhir setiap pekerjaan video, apa pun alat produksinya.
---

# Gerbang Kualitas Video

Skill ini diadaptasi dari skill lokal Yudhis `gerbang_video_anti_slop`, ditulis sendiri untuk Muse atas perintah Yudhis 26 Nov 2026. Video tidak boleh AI-slop. Contoh yang gagal menurutnya adalah video teks diam di latar datar tanpa efek dan tanpa gerak. Gerbang ini ada supaya contoh seperti itu tidak pernah terkirim lagi sebagai hasil jadi.

## Fakta jalur render di VM ini

- Remotion tidak bisa render di VM ini. Chrome di sini terikat kebijakan VM dan mati saat dijalankan langsung, dan unduhan Chromium standar gagal. Jangan menyuruh atau mencoba render Remotion di VM ini seolah bisa.
- Jalur render yang terbukti di VM ini adalah FFmpeg 8.1. Semua loop periksa di gerbang ini memakai FFmpeg.
- Proyek Remotion tetap ditulis lengkap dan benar, lalu dirender di laptop atau VPS. Untuk membuktikan kualitasnya dari VM ini, buat versi pratayang geraknya dengan FFmpeg atau ekstrak komposisi frame kuncinya sebagai gambar, dan katakan dengan jelas bahwa render akhir Remotion belum dijalankan.

## Larangan keras

- Video polos statis: teks diam di latar warna datar tanpa gerak apa pun dari awal sampai akhir. Ini definisi gagal otomatis.
- Semua elemen masuk sekaligus di frame pertama tanpa jenjang.
- Gerakan linear kaku untuk elemen UI dan teks. Linear hanya boleh untuk latar yang memang bergerak konstan, misalnya gulir kredit.
- Musik atau suara absen total tanpa alasan yang ditulis. Video bisu hanya boleh bila memang dirancang bisu dan itu dinyatakan di laporan.
- Satu font satu ukuran untuk semua teks. Judul, isi, dan keterangan harus berbeda tingkat.
- Warna mentah dari rekaman tanpa grade sama sekali, kecuali rekaman memang sudah jadi dan alasannya ditulis.

## Aturan gerak

- Easing untuk semua entrance dan transisi: ease-out untuk masuk, ease-in untuk keluar, atau kurva spring untuk elemen yang memantul halus. Di Remotion pakai spring atau easing bezier, bukan interpolasi linear mentah. Di FFmpeg, tiru dengan zoompan yang melambat dan fade dengan durasi yang cukup.
- Entrance berjenjang: elemen masuk bergiliran dengan jeda 80 sampai 150 milidetik antar elemen, bukan serentak.
- Transisi bermakna: potongan mengikuti isi, potong di gerakan, di ketukan musik, atau di perubahan topik, bukan asal menyambung. Crossfade hanya untuk perubahan suasana, whip atau slide hanya bila arah geraknya nyambung dengan isi frame.
- Gambar diam wajib bergerak: ken burns, zoom masuk atau keluar perlahan 5 sampai 10 persen selama tampil, atau geser kamera halus. Gambar diam yang benar-benar beku lebih dari 2 detik tanpa alasan adalah gagal.
- Tidak ada frame mati: setiap detik video harus ada gerak, perubahan, atau informasi baru. Periksa ini di lembar kontak frame, bukan dari ingatan.

## Tipografi

- Hirarki minimal tiga tingkat: judul utama paling besar dan tebal, teks pendukung sedang, keterangan kecil. Rasio ukuran judul terhadap isi minimal 1.8 kali.
- Teks di layar tidak boleh menabrak zona UI TikTok: minimal 150 piksel dari bawah dan 120 piksel dari kanan pada kanvas 1080x1920.
- Kontras teks terhadap latar minimal setara rasio 4.5 banding 1. Bila latar ramai, pakai garis tepi, bayangan, atau pelat warna di belakang teks.
- Maksimal dua keluarga font dalam satu video, dan konsisten di semua video satu seri.

## Desain suara

- Ada musik latar atau SFX yang mendukung isi, dengan loudness akhir sekitar -14 LUFS dan true peak maksimal -1 dB, ukur dengan loudnorm FFmpeg.
- Musik turun 4 sampai 6 dB di bawah suara bicara atau suara aksi utama, dan naik lagi di jeda.
- Efek suara di titik penting, kill, transisi besar, atau muncul harga, jauh lebih efektif daripada musik keras sepanjang video. Satu dua SFX yang tepat lebih baik daripada tidak ada sama sekali.

## Color grade

- Terapkan grade sederhana dan konsisten: koreksi exposure dan white balance dulu, lalu naikkan saturasi dan kontras secukupnya. Contoh FFmpeg yang teruji di repo ini:

```bash
ffmpeg -i mentah.mp4 -vf "eq=contrast=1.06:saturation=1.12:brightness=0.01" grade.mp4
```

Hasil tes: dari sumber 297227 byte menjadi 322777 byte pada durasi 10.0 detik.

- Untuk gameplay, grade tidak boleh mengubah warna tim atau indikator penting sampai sulit dibaca.
- Satu seri video memakai grade yang sama supaya feed terlihat satu keluarga.

## Loop wajib: render, ekstrak frame, periksa, perbaiki

Tidak ada video yang dikirim tanpa melewati loop ini minimal satu putaran penuh.

1. Render ke berkas akhir dengan setelan ekspor tujuan, misalnya 1080x1920 untuk TikTok.
2. Ekstrak frame contoh di beberapa titik waktu, termasuk detik pertama, tengah, dan akhir:

```bash
ffmpeg -ss 0.5 -i hasil.mp4 -frames:v 1 frame-awal.png
ffmpeg -ss 5 -i hasil.mp4 -frames:v 1 frame-tengah.png
ffmpeg -ss 12 -i hasil.mp4 -frames:v 1 frame-akhir.png
```

Contoh nyata dari tes repo ini: frame detik 0.5 menghasilkan `frame-awal.png` 48018 byte.

3. Buat juga lembar kontak untuk membaca gerak keseluruhan:

```bash
ffmpeg -i hasil.mp4 -vf "fps=1/2,scale=270:480,tile=4x4" lembar-kontak.png
```

Contoh nyata: `lembar-kontak.png` 72345 byte.

4. Periksa frame dan lembar kontak itu secara visual dengan alat baca gambar. Yang diperiksa: teks terbaca dan tidak tertabrak zona UI, hirarki jelas, tidak ada frame beku yang panjang, warna konsisten, tidak ada elemen kepotong aneh.
5. Temuan ditulis, diperbaiki di sumbernya, kode komposisi atau perintah FFmpeg, lalu render ulang dan ekstrak frame lagi. Ulangi sampai checklist di bawah lulus semua atau sisa gagalnya dinyatakan terang-terangan.
6. Laporkan hanya sesudah loop ini, dengan checklist di bawah terisi apa adanya.

## Checklist lulus atau gagal

Isi tiap baris dengan LULUS atau GAGAL plus satu kalimat bukti. Baris yang GAGAL tidak boleh disembunyikan. Video dengan baris GAGAL hanya boleh dikirim bila diberi label pratayang dan gagalnya disebutkan di pesan yang sama.

- Gerak: tidak ada segmen beku lebih dari 2 detik tanpa alasan, semua entrance memakai easing dan berjenjang.
- Tipografi: hirarki tiga tingkat terlihat di frame contoh, teks aman dari zona UI TikTok, kontras cukup.
- Suara: musik atau SFX hadir, loudness terukur sekitar -14 LUFS, suara utama tidak tenggelam.
- Warna: grade diterapkan dan konsisten antar frame contoh.
- Isi: tidak ada klaim palsu, angka dan harga berasal dari sumber nyata yang disebut.
- Teknis: resolusi, fps, dan codec sesuai tujuan, berkas bisa diputar sampai habis tanpa rusak, cek dengan ffprobe dan decode penuh satu kali.
