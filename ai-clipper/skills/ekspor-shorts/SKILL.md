---
name: ekspor-shorts
description: Ekspor klip vertikal untuk TikTok, Reels, dan Shorts dengan resolusi, durasi, bitrate, codec, dan loudness yang benar, plus pemeriksaan akhir sebelum unggah. Pakai saat pengguna minta ekspor, render akhir, atau setelan unggah untuk TikTok, Reels, atau Shorts.
---

# Ekspor untuk TikTok, Reels, dan Shorts

Klip yang bagus bisa rusak di tahap ekspor bila codec, resolusi, atau loudness salah. Preset di bawah memakai encoder yang sama dengan yang teruji di repo ini. Semua preset menghasilkan kanvas 1080x1920.

## 1. Spesifikasi tiap platform

| | TikTok | Reels | Shorts |
|---|---|---|---|
| Resolusi | 1080x1920 | 1080x1920 | 1080x1920 |
| Rasio | 9:16 | 9:16 | 9:16 |
| Durasi maksimal | 10 menit | 90 detik | 3 menit |
| Durasi ideal klip | 15 sampai 60 detik | 15 sampai 60 detik | 15 sampai 60 detik |
| Video codec | H.264 | H.264 | H.264 |
| Audio | AAC 128k, 48 kHz | AAC 128k, 48 kHz | AAC 128k, 48 kHz |
| Loudness | sekitar -14 LUFS | sekitar -14 LUFS | sekitar -14 LUFS |

Angka durasi maksimal di atas adalah batas platform saat dokumen ini ditulis, bukan hasil tes. Periksa batas terbaru di halaman bantuan resmi tiap platform sebelum mengunggah klip yang panjang.

## 2. Preset TikTok

```bash
ffmpeg -i klip-subtitle.mp4 -c:v libx264 -profile:v high -pix_fmt yuv420p -crf 20 -preset medium -c:a aac -b:a 128k -ar 48000 -af loudnorm=I=-14:TP=-1.0:LRA=11 -movflags +faststart tiktok.mp4
```

Hasil nyata di VM ini: `tiktok.mp4` 1110572 byte dari `klip-subtitle.mp4` 829487 byte, durasi 15.1 detik dari 15.0 detik. Durasi bertambah 0.1 detik karena loudnorm satu lintasan. Profil H.264 high, yuv420p, faststart aktif supaya video bisa diputar sebelum unduhan selesai.

## 3. Preset Reels

Sama dengan TikTok, tapi CRF 18 untuk kualitas sedikit lebih tinggi karena Reels mengompres ulang cukup agresif:

```bash
ffmpeg -i klip-subtitle.mp4 -c:v libx264 -profile:v high -pix_fmt yuv420p -crf 18 -preset medium -c:a aac -b:a 128k -ar 48000 -af loudnorm=I=-14:TP=-1.0:LRA=11 -movflags +faststart reels.mp4
```

Perintah ini memakai filter dan encoder yang sama dengan preset TikTok yang teruji di atas, tapi preset Reels ini sendiri belum dijalankan ujung ke ujung di VM ini, lihat TESTED.md.

## 4. Preset Shorts

Sama dengan TikTok, tapi CRF 18 dan preset slow untuk kualitas maksimal pada klip pendek:

```bash
ffmpeg -i klip-subtitle.mp4 -c:v libx264 -profile:v high -pix_fmt yuv420p -crf 18 -preset slow -c:a aac -b:a 128k -ar 48000 -af loudnorm=I=-14:TP=-1.0:LRA=11 -movflags +faststart shorts.mp4
```

Perintah ini memakai filter dan encoder yang sama dengan preset TikTok yang teruji di atas, tapi preset Shorts ini sendiri belum dijalankan ujung ke ujung di VM ini, lihat TESTED.md.

## 5. Ukur loudness sebelum ekspor

```bash
ffmpeg -i klip-vertikal.mp4 -af loudnorm=I=-14:TP=-1.0:LRA=11:print_format=json -f null -
```

Bila hasil ukur jauh dari target, terapkan loudnorm dua lintasan dengan nilai hasil ukur untuk hasil yang akurat. Satu lintasan seperti di preset di atas cukup bila waktu sempit. Perintah ukur loudnorm yang sama teruji di repo ai-video-editing dengan output integrated loudness -14.05 LUFS.

## 6. Periksa berkas akhir sebelum unggah

Jalankan tiga cek ini pada tiap berkas final:

```bash
ffprobe -v error -show_entries stream=width,height,codec_name -show_entries format=duration,size -of default=noprint_wrappers=1 tiktok.mp4
ffmpeg -v error -i tiktok.mp4 -f null -
ls -l tiktok.mp4
```

Lolos bila resolusi 1080x1920, codec video h264 dan audio aac, decode penuh ke null tanpa error, durasi sesuai rencana, dan ukuran wajar untuk durasinya. Klip 15 detik di atas 5 MB patut dicurigai ada yang salah dengan CRF atau preset. Klip yang gagal satu cek tidak diunggah sebelum diperbaiki.
