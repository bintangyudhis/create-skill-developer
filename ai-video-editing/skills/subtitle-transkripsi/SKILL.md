---
name: subtitle-transkripsi
description: Transkripsi audio ke teks dan subtitle dengan Whisper, faster-whisper, atau whisper.cpp. Hasilkan SRT dan VTT, bakar subtitle ke video, dan sinkronkan subtitle yang meleset. Pakai saat pengguna minta transkrip, caption, subtitle, atau teks di video dari ucapan.
---

# Subtitle dan Transkripsi

Ubah ucapan di video menjadi teks dan subtitle. Jalur utama adalah Whisper openai-whisper. Alternatif yang lebih cepat adalah faster-whisper, dan yang paling ringan adalah whisper.cpp. Semua sumber terverifikasi di CURATION.md repo ai-video-editing.

## 1. Siapkan audio

Ekstrak audio ke WAV 16 kHz mono, format yang diharapkan Whisper:

```bash
ffmpeg -i video.mp4 -vn -ac 1 -ar 16000 audio16k.wav
```

## 2. Transkripsi dengan Whisper

Model `tiny` paling cepat, `base` seimbang, `small` dan `medium` lebih akurat untuk video panjang atau berisik. Model pertama yang dipakai mengunduh berkas puluhan sampai ratusan MB.

```bash
whisper audio16k.wav --model base --language id --output_format srt --output_dir hasil
```

Hasilnya berkas `hasil/audio16k.srt` dengan cap waktu per segmen. Untuk bahasa Inggris ganti `--language en`. Tanpa `--language`, Whisper menebak bahasanya sendiri.

Contoh nyata dari tes repo ini. Perintah dengan model `tiny` pada audio nada sine 440 Hz murni menghasilkan SRT 160 byte dengan 4 segmen berisi kata "Mereka". Audio itu tanpa ucapan, jadi kata tersebut adalah halusinasi model pada audio non-ucapan, bukan transkripsi yang benar. Pelajarannya: jangan percaya transkrip tanpa memeriksa. Selalu baca hasil SRT sebelum membakarnya ke video.

## 3. Format SRT dan VTT

SRT memakai koma untuk milidetik dan penomoran tiap baris:

```text
1
00:00:01,000 --> 00:00:03,000
Halo, ini contoh subtitle.

2
00:00:05,000 --> 00:00:08,000
Baris kedua subtitle contoh.
```

VTT sama strukturnya, tapi memakai titik untuk milidetik dan baris pertama wajib `WEBVTT`:

```text
WEBVTT

00:00:01.000 --> 00:00:03.000
Halo, ini contoh subtitle.
```

Konversi SRT ke VTT dengan FFmpeg:

```bash
ffmpeg -i subtitle.srt subtitle.vtt
```

## 4. Bakar subtitle ke video

Bakar SRT ke video dengan gaya yang bisa dibaca:

```bash
ffmpeg -i video.mp4 -vf "subtitles=video.srt:force_style='FontName=DejaVu Sans,FontSize=28,PrimaryColour=&HFFFFFF&,OutlineColour=&H80000000&,BorderStyle=1,Outline=2'" -c:a copy bercaption.mp4
```

Contoh nyata dari tes repo ini. Dengan `contoh.srt` dua baris, hasil `bercaption.mp4` 328610 byte dan 10.0 detik, dan decode penuh ke null lolos tanpa error.

Untuk gaya kata per kata ala Hormozi, hasilkan ASS dari transkrip dengan cap waktu kata, lalu bakar dengan filter `ass`:

```bash
ffmpeg -i video.mp4 -vf "ass=caption.ass" -c:a copy bercaption.mp4
```

Whisper dengan `--word_timestamps True` memberi cap waktu per kata untuk membangun ASS itu. Opsi ini hanya didukung model openai-whisper, bukan faster-whisper.

## 5. Sinkronisasi subtitle yang meleset

Bila subtitle seragam meleset beberapa detik, geser dengan `-itsoffset` saat membakar:

```bash
ffmpeg -itsoffset 0.5 -i video.mp4 -vf "subtitles=video.srt" -c:a copy bercaption.mp4
```

Nilai positif menggeser subtitle lebih lambat, nilai negatif lebih cepat. Ukur selisihnya di satu baris yang jelas dulu, jangan tebak.

Bila melesetnya tidak seragam, perbaiki cap waktu di berkas SRT secara manual atau transkripsi ulang dengan model yang lebih besar. Jangan menggeser asal.

## 6. Alternatif transkripsi

faster-whisper, lebih cepat dan hemat RAM karena memakai CTranslate2:

```bash
pip install faster-whisper
```

whisper.cpp, port C dan C++ yang ringan untuk mesin tanpa GPU:

```bash
git clone https://github.com/ggml-org/whisper.cpp
```

Keduanya belum diuji di VM ini, lihat TESTED.md. Perintah di atas mengikuti README resmi tiap proyek.

## 7. Aturan sebelum membakar

- Baca SRT hasil transkripsi. Perbaiki nama orang, istilah teknis, dan angka yang salah dengar.
- Cek satu baris subtitle di frame hasil bakar sebelum membakar seluruh video panjang.
- Simpan SRT mentah hasil transkripsi. Jangan hanya simpan video hasil bakar, karena teksnya tidak bisa diedit lagi.
