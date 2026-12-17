---
name: ffmpeg-dasar
description: Edit video dasar dengan FFmpeg 8.1. Potong, gabung, resize dan reframe, konversi format, dan kompresi. Pakai saat pengguna minta potong video, gabung klip, ubah ukuran atau format, atau perkecil ukuran berkas. Perintah di sini diuji nyata di VM ini, lihat TESTED.md di repo ai-video-editing.
---

# FFmpeg Dasar

Edit video dengan FFmpeg dari baris perintah. Semua perintah memakai FFmpeg 8.1 yang terpasang di VM ini. Ganti nama berkas contoh dengan berkas nyata tiap pekerjaan.

## 1. Periksa video dulu

Sebelum mengedit, ketahui durasi, resolusi, dan codec sumbernya:

```bash
ffprobe -v error -show_entries format=duration,size -show_entries stream=codec_name,width,height,r_frame_rate -of default=noprint_wrappers=1 video.mp4
```

Contoh nyata dari tes repo ini. Sumber `sampel.mp4` berdurasi 10.0 detik, 1280x720, 30 fps, h264 dan aac, 297227 byte.

## 2. Potong

Potong dengan re-encode supaya titik potong tepat di frame yang dimaksud, bukan di keyframe terdekat:

```bash
ffmpeg -ss 00:00:02 -i video.mp4 -t 4 -c:v libx264 -crf 18 -preset veryfast -c:a aac potong.mp4
```

Contoh nyata. Dari sumber 10.0 detik, hasil `potong.mp4` berdurasi 4.0 detik dan 100824 byte.

Potong cepat tanpa re-encode hanya akurat di keyframe. Pakai bila kecepatan lebih penting dari ketepatan titik potong:

```bash
ffmpeg -ss 00:00:02 -i video.mp4 -t 4 -c copy potong-cepat.mp4
```

## 3. Gabung

Gabung berkas dengan codec yang sama tanpa re-encode. Tulis daftar dulu:

```bash
printf 'file klip1.mp4\nfile klip2.mp4\n' > gabung.txt
ffmpeg -f concat -safe 0 -i gabung.txt -c copy gabung.mp4
```

Contoh nyata. Dua salinan sumber 10.0 detik menghasilkan `gabung.mp4` 20.02 detik dan 593205 byte.

Bila codec atau resolusi klip berbeda, re-encode semuanya ke setelan yang sama dulu, baru gabung.

## 4. Resize dan reframe

Turunkan resolusi ke 720p:

```bash
ffmpeg -i video.mp4 -vf scale=1280:720 -c:v libx264 -crf 20 -preset veryfast -c:a copy video-720p.mp4
```

Reframe 16:9 ke vertikal 9:16 dengan crop tengah. Contoh sumber 1920x1080:

```bash
ffmpeg -i video.mp4 -vf "crop=608:1080:656:0,scale=1080:1920:flags=lanczos" -c:a copy vertikal.mp4
```

Lebar crop adalah tinggi sumber kali 9 banding 16, dibulatkan ke angka genap, dan x adalah sisa lebar dibagi dua. Contoh nyata dari tes. Sumber 1280x720 di-crop ke 405x720 lalu di-scale ke 1080x1920, hasil `vertikal.mp4` 378419 byte dan 10.0 detik.

Bila HUD dan ujung layar penting, pakai latar blur sebagai gantinya:

```bash
ffmpeg -i video.mp4 -vf "split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,gblur=sigma=40[bg];[b]scale=1080:-2[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2" vertikal-blur.mp4
```

## 5. Konversi format

Ke WebM VP9 dengan audio Opus:

```bash
ffmpeg -i video.mp4 -c:v libvpx-vp9 -crf 30 -b:v 0 -c:a libopus -b:a 96k video.webm
```

Contoh nyata. Dari sumber 297227 byte, hasil `sampel.webm` 387703 byte dan 10.02 detik. VP9 pada CRF 30 di konten testsrc ini tidak lebih kecil dari h264 CRF 18, jadi jangan anggap WebM selalu lebih kecil. Ukur tiap konten.

Ke MP4 h264 yang aman diputar di mana saja:

```bash
ffmpeg -i video.mp4 -c:v libx264 -profile:v high -pix_fmt yuv420p -crf 18 -preset slow -c:a aac -b:a 320k -ar 48000 -movflags +faststart video-final.mp4
```

## 6. Kompresi

Turunkan CRF untuk kualitas, naikkan CRF untuk ukuran kecil. CRF 18 kualitas tinggi, CRF 23 bawaan, CRF 28 hemat ukuran:

```bash
ffmpeg -i video.mp4 -vf scale=1280:720 -c:v libx264 -crf 28 -preset veryfast -c:a aac -b:a 96k kompres.mp4
```

Contoh nyata. Dari sumber 297227 byte, hasil `kompres.mp4` 224470 byte pada resolusi yang sama, sekitar 24 persen lebih kecil.

Jangan kompres dua kali dari berkas yang sudah terkompresi bila bisa dihindari. Kompresi ganda menurunkan kualitas tanpa banyak menghemat ukuran. Selalu kompres dari sumber terbaik yang ada.

## 7. Ubah kecepatan

Percepat 1.25 kali dengan koreksi nada audio:

```bash
ffmpeg -i video.mp4 -vf "setpts=0.8*PTS" -af "atempo=1.25" -c:v libx264 -crf 18 -preset veryfast cepat.mp4
```

Contoh nyata. Dari 10.0 detik, hasil `cepat.mp4` 8.03 detik dan 252294 byte. Aturan setpts: 0.8 berarti 1.25 kali lebih cepat, 2.0 berarti setengah kecepatan. atempo hanya menerima 0.5 sampai 100, jadi untuk 0.25 pakai dua atempo 0.5 berurutan.

## 8. Keluaran yang selalu dilaporkan

Setiap selesai mengedit, laporkan tiga hal: jalur berkas hasil, durasi hasil dari ffprobe, dan ukuran berkas hasil. Tanpa ketiganya, pengguna tidak bisa memastikan hasilmu benar.
