---
name: deteksi-momen
description: Cari momen menarik di video panjang dari transkrip SRT dengan skor pertanyaan, angka, emosi, dan rasa ingin tahu, plus deteksi jeda dan adegan dengan FFmpeg dan PySceneDetect. Pakai saat pengguna minta momen terbaik, bagian paling menarik, atau calon klip dari video panjang.
---

# Deteksi Momen Menarik

Jangan menonton video panjang dari awal sampai akhir untuk mencari klip. Saring dulu dari transkrip, lalu periksa hanya calon momennya secara visual. Satu klip yang kuat berisi satu momen utuh, bukan kumpulan potongan acak.

## 1. Skor segmen dari transkrip

Pakai skrip di repo ini, `examples/scripts/score-moments.py`. Aturan skornya:

- Pertanyaan, ada tanda tanya: +3. Pertanyaan membuat penonton menunggu jawaban.
- Angka atau persen: +2. Angka konkret lebih menarik daripada klaim umum.
- Kata emosi atau penekanan, misalnya luar biasa, gagal, rahasia, gratis, wajib, jangan: +2.
- Kata rasa ingin tahu, misalnya kenapa, bagaimana, jawabannya, coba, ternyata: +1.
- Segmen di bawah 2 detik: -1, susah dipotong jadi klip utuh.
- Segmen di atas 12 detik: -1, kemungkinan berisi jeda.

Jalankan:

```bash
python3 examples/scripts/score-moments.py transkrip.srt
```

Contoh nyata dari tes repo ini pada `examples/contoh-transkrip.srt`, 5 segmen:

```text
8 poin | 005.0-9.0 | Kenapa 90 persen video gagal di tiga detik pertama? | pertanyaan +3; angka +2; emosi (gagal) +2; rasa ingin tahu (kenapa, pertama) +1
3 poin | 015.0-19.0 | Saya coba cara ini dan hasilnya luar biasa, tonton sampai habis. | emosi (luar biasa) +2; rasa ingin tahu (coba) +1
1 poin | 010.0-14.0 | Jawabannya sederhana, hooknya lemah dan tidak ada bukti. | rasa ingin tahu (jawabannya) +1
1 poin | 020.0-24.0 | Pertama, potong bagian yang sepi. Kedua, perbesar subjeknya. | rasa ingin tahu (pertama, kedua) +1
0 poin | 001.0-4.0 | Halo semuanya, selamat datang di video ini. | -
```

Segmen 2 dengan 8 poin adalah calon klip terbaik. Segmen 1 mendapat 0 poin, sapaan pembuka hampir tidak pernah layak jadi klip.

## 2. Gabung segmen yang berdekatan

Satu momen sering terpecah jadi dua segmen SRT yang bersebelahan. Bila dua segmen berskor tinggi berjarak di bawah 3 detik, gabung jadi satu calon momen. Bila segmen berskor tinggi dikelilingi segmen berskor 0, potong rapat di segmen itu saja dan jangan seret konteks yang membosankan.

## 3. Cari momen dari suara

Lonjakan suara, tawa, atau tepuk tangan adalah penanda momen ramai. Cari bagian yang tidak senyap:

```bash
ffmpeg -i video.mp4 -af silencedetect=noise=-28dB:d=0.3 -f null - 2>&1 | grep -E "silence_(start|end)"
```

Bagian di antara silence_end dan silence_start berikutnya adalah bagian bersuara. Momen yang kuat biasanya ada di sana, bukan di tengah jeda panjang. Perintah silencedetect yang sama teruji di repo ai-video-editing dengan jeda 4 sampai 6 detik terdeteksi tepat.

## 4. Cari momen dari perubahan adegan

Perubahan adegan cepat adalah penanda aksi atau pergantian topik. Catat cap waktunya:

```bash
ffmpeg -i video.mp4 -vf "select='gt(scene,0.4)',showinfo" -f null - 2>&1 | grep showinfo | grep -o "pts_time:[0-9.]*"
```

Untuk deteksi adegan yang lebih rapi, pakai PySceneDetect:

```bash
pip install scenedetect
scenedetect -i video.mp4 detect-content list-scenes
```

Perintah PySceneDetect memakai sintaks dari README resminya dan belum diuji di VM ini, lihat TESTED.md.

## 5. Potong otomatis dengan auto-editor

Bila video punya banyak jeda, auto-editor bisa memotong bagian sepi secara otomatis sebelum skor momen dijalankan:

```bash
pip install auto-editor
auto-editor video.mp4 --margin 0.2s --silent-threshold 4%
```

Perintah di atas memakai sintaks dari README resmi auto-editor dan belum diuji di VM ini, lihat TESTED.md. Jangan jadikan hasil auto-editor sebagai klip final tanpa menontonnya. Alat ini memotong jeda, bukan memilih momen.

## 6. Periksa calon momen secara visual

Ambil gambar contoh di sekitar tiap calon momen sebelum memotong:

```bash
ffmpeg -ss 00:00:05 -i video.mp4 -vf fps=1/2 -frames:v 10 kandidat-%02d.png
```

Pilih 1 sampai 3 momen terbaik per video. Potong dengan re-encode supaya titik potong tepat di frame yang dimaksud:

```bash
ffmpeg -ss 5 -i video.mp4 -t 15 -c:v libx264 -crf 18 -preset veryfast -c:a aac klip.mp4
```

Mulai potongan 0,5 detik sebelum momen supaya penonton sempat membaca situasi, dan akhiri 0,5 detik sesudah kalimat terakhir selesai. Hasil nyata di VM ini: klip 15 detik dari sumber 30 detik berukuran 407366 byte dari 872482 byte. Lihat `examples/before-after.md`.
