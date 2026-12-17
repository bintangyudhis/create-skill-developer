---
name: reframe-vertikal
description: Ubah klip 16:9 jadi vertikal 9:16 dengan FFmpeg, crop tengah atau latar blur, dengan posisi subjek yang benar dan zona aman UI TikTok, Reels, dan Shorts. Pakai saat pengguna minta video vertikal, reframe, atau klip 9:16 dari video landscape.
---

# Reframe Vertikal 9:16

Kanvas akhir wajib 1080x1920. Ada dua cara, putuskan dari isi klipnya. Semua perintah memakai FFmpeg 8.1 yang terpasang di VM ini. Teknik ini diadaptasi dari skill edit-klip-valorant milik Yudhis (bintangyudhis), dengan angka yang teruji ulang di repo ini.

## 1. Crop tengah, untuk subjek di tengah layar

Dipakai bila aksi atau pembicara ada di tengah dan tepi layar boleh hilang. Lebar crop adalah tinggi sumber kali 9/16, dibulatkan ke angka genap, dan x adalah sisa lebar dibagi dua.

Contoh sumber 1280x720:

```bash
ffmpeg -i klip.mp4 -vf "crop=405:720:437:0,scale=1080:1920:flags=lanczos" -c:a copy klip-vertikal.mp4
```

Hasil nyata di VM ini: klip 15 detik 407366 byte jadi 1080x1920 563897 byte, durasi tetap 15.0 detik.

Contoh sumber 1920x1080:

```bash
ffmpeg -i klip.mp4 -vf "crop=608:1080:656:0,scale=1080:1920:flags=lanczos" -c:a copy klip-vertikal.mp4
```

Bila subjek tidak di tengah, geser x ke arah subjek. Contoh subjek di sepertiga kiri sumber 1920x1080, crop 608 lebar mulai x=300:

```bash
ffmpeg -i klip.mp4 -vf "crop=608:1080:300:0,scale=1080:1920:flags=lanczos" -c:a copy klip-vertikal.mp4
```

Jangan crop tengah bila teks penting, HUD, atau wajah kedua ada di tepi. Pakai latar blur di bawah ini.

## 2. Latar blur, untuk tepi layar yang penting

Video utuh tampil mengambang di atas salinan buram dari dirinya. Cocok untuk gameplay dengan HUD, tutorial dengan teks di tepi, atau wawancara dua orang.

```bash
ffmpeg -i klip.mp4 -vf "split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,gblur=sigma=40[bg];[b]scale=1080:-2[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2" -c:a copy klip-blur.mp4
```

Hasil nyata di VM ini: klip 15 detik yang sama jadi 1080x1920 1063046 byte, hampir dua kali lipat crop tengah karena latar blur menyimpan detail di seluruh kanvas. Durasi tetap 15.0 detik.

Aturan sigma blur: 30 sampai 50 untuk latar yang halus tanpa mengganggu. Di bawah 20 latar masih terbaca dan mengganggu, di atas 60 latar jadi noda warna tanpa tekstur.

## 3. Posisi subjek

- Wajah atau subjek utama di sepertiga atas kanvas vertikal, bukan di tengah persis. Mata penonton mulai dari atas.
- Jangan letak teks atau wajah di 150 piksel terbawah dan 120 piksel dari tepi kanan pada kanvas 1080x1920. Di sana ada tombol suka, komentar, dan caption bawaan platform.
- Jangan letak teks penting di 200 piksel teratas. Di sana ada nama akun dan tombol kembali.
- Bila subjek bergerak kiri kanan, kunci posisi crop ke jalurnya, bukan ke tengah yang diam. Subjek yang keluar frame adalah reframe yang gagal.

## 4. Zoom punch-in untuk momen puncak

Bila momen puncak butuh tekanan lebih, zoom masuk ke tengah sebentar. Contoh zoom tetap 150 persen untuk sumber 1920x1080, crop 1280x720 di titik tengah lalu kembalikan ke 1920x1080 sebelum reframe:

```bash
ffmpeg -i klip.mp4 -vf "crop=1280:720:320:180,scale=1920:1080:flags=lanczos" zoom.mp4
```

Pakai zoom hanya di 1 sampai 2 momen puncak per klip. Zoom di semua potongan membuat penonton pusing dan efeknya hilang.

## 5. Periksa hasil sebelum lanjut

Ekstrak satu frame dari awal, tengah, dan akhir klip vertikal dan lihat ketiganya:

```bash
ffmpeg -ss 1 -i klip-vertikal.mp4 -frames:v 1 cek-awal.png
ffmpeg -ss 7 -i klip-vertikal.mp4 -frames:v 1 cek-tengah.png
ffmpeg -ss 14 -i klip-vertikal.mp4 -frames:v 1 cek-akhir.png
```

Lolos bila subjek tidak terpotong di ketiganya, teks tidak tertutup zona aman, dan latar blur tidak lebih terang dari video utama. Bila satu frame gagal, perbaiki posisi crop atau ganti ke latar blur, jangan lanjut ke subtitle.
