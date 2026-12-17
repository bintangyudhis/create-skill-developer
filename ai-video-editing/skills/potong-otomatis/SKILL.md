---
name: potong-otomatis
description: Potong video otomatis. Deteksi jeda dan bagian senyap, deteksi perubahan adegan, dan potong berbasis transkrip. Pakai saat pengguna minta hapus jeda, jump cut otomatis, cari momen, atau potong video panjang berdasarkan isi ucapan.
---

# Potong Otomatis

Potong video tanpa menonton dari awal sampai akhir. Saring dulu calon momennya, lalu potong hanya yang terpilih.

## 1. Deteksi jeda dengan silencedetect

Cari bagian senyap di audio. Bagian di antara silence_end dan silence_start berikutnya adalah bagian bersuara:

```bash
ffmpeg -i video.mp4 -af silencedetect=noise=-30dB:d=0.5 -f null - 2>&1 | grep -E "silence_(start|end)"
```

Contoh nyata dari tes repo ini. Pada video dengan jeda buatan detik 4 sampai 6, hasilnya `silence_start: 4` dan `silence_end: 6.000023` dengan durasi jeda 2.000023 detik. Deteksi tepat.

Atur ambangnya dari isi video. Ambang -30 dB cocok untuk rekaman bicara bersih. Untuk rekaman berisik, turunkan ke -25 dB supaya derau tidak dianggap suara. Untuk rekaman sangat bersih, naikkan ke -35 dB. Durasi minimum 0.5 detik mengabaikan jeda antar kata yang wajar.

Skrip `examples/scripts/jumpcut.sh` di repo ini menjalankan deteksi dan mencetak daftar jeda. Skrip itu sendiri belum dijalankan ujung ke ujung, lihat TESTED.md.

## 2. Potong berbasis transkrip

Alurnya tiga langkah:

1. Transkripsi audio dengan Whisper, lihat skill `subtitle-transkripsi`. Hasilnya SRT dengan cap waktu tiap segmen.
2. Baca transkrip dan tandai segmen yang mau dibuang: jeda panjang, pengulangan, filler, atau bagian di luar topik.
3. Potong tiap segmen yang dipertahankan dengan perintah potong dari skill `ffmpeg-dasar`, lalu gabung dengan concat demuxer.

Contoh. Transkrip menunjukkan isi penting di detik 12 sampai 40 dan detik 55 sampai 90:

```bash
ffmpeg -ss 12 -i video.mp4 -t 28 -c:v libx264 -crf 18 -preset veryfast -c:a aac bagian1.mp4
ffmpeg -ss 55 -i video.mp4 -t 35 -c:v libx264 -crf 18 -preset veryfast -c:a aac bagian2.mp4
printf 'file bagian1.mp4\nfile bagian2.mp4\n' > gabung.txt
ffmpeg -f concat -safe 0 -i gabung.txt -c copy hasil.mp4
```

Jangan memotong di tengah kata. Beri padding 0.1 sampai 0.2 detik di awal tiap segmen supaya awal kata tidak terpotong.

## 3. Deteksi perubahan adegan

Cari titik perubahan adegan dengan filter scene:

```bash
ffmpeg -i video.mp4 -vf "select='gt(scene,0.4)',showinfo" -f null - 2>&1 | grep showinfo | grep -o "pts_time:[0-9.]*"
```

Contoh nyata dari tes repo ini. Pada pola testsrc 10 detik, perintah ini menemukan 2 perubahan adegan. Ambang 0.4 cocok untuk potongan kasar. Naikkan ke 0.5 bila terlalu banyak titik palsu dari gerakan kamera, turunkan ke 0.3 bila adegan yang berubah pelan terlewat.

Untuk deteksi adegan yang lebih rapi, pakai PySceneDetect:

```bash
pip install scenedetect
scenedetect -i video.mp4 detect-content list-scenes
scenedetect -i video.mp4 detect-content split-video
```

PySceneDetect belum diuji di VM ini, lihat TESTED.md. Perintah di atas mengikuti README resmi proyek Breakthrough/PySceneDetect.

## 4. Potong otomatis penuh dengan auto-editor

auto-editor menganalisis audio dan gerak, lalu memotong bagian yang tidak lolos ambang:

```bash
pip install auto-editor
auto-editor video.mp4 --margin 0.2s --edit audio:threshold=-30dB
```

Opsi `--margin` memberi jeda aman di ujung tiap potongan supaya awal suara tidak terpotong. auto-editor belum diuji di VM ini, lihat TESTED.md. Perintah di atas mengikuti README resmi proyek wyattblue/auto-editor.

## 5. Cari momen dari lonjakan suara

Untuk rekaman gameplay atau acara ramai, lonjakan suara adalah penanda momen. Cari bagian yang tidak senyap dengan silencedetect, lalu ambil gambar contoh di sekitar tiap calon momen sebelum memotong:

```bash
ffmpeg -ss 00:12:30 -i rekaman.mp4 -vf fps=1/2 -frames:v 10 kandidat-%02d.png
```

Pilih 1 sampai 3 momen terbaik per video. Klip pendek yang kuat berisi satu momen utuh, bukan kumpulan potongan acak. Detail teknik klip gameplay ada di skill `klip-gameplay`.

## 6. Aturan sebelum potong otomatis dikirim

- Periksa daftar jeda dan daftar adegan sebelum memotong. Deteksi otomatis bisa salah di audio berisik.
- Tonton hasil potong minimal sekali sampai habis. Potong otomatis yang tidak diperiksa sering membuang awal kata atau menyisakan jeda canggung.
- Simpan daftar segmen yang dibuang. Bila pengguna protes ada bagian hilang, daftar itu yang dipakai untuk mengembalikan.
