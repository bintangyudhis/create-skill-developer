---
name: subtitle-animasi
description: Bakar subtitle kata per kata gaya TikTok ke video vertikal dengan FFmpeg dan format ASS, termasuk gaya karaoke, warna dan posisi yang terbaca di HP, plus konversi SRT ke ASS. Pakai saat pengguna minta caption, subtitle animasi, teks kata per kata, atau karaoke di video.
---

# Subtitle Animasi Kata per Kata

Subtitle di klip pendek bukan sekadar teks. Penonton sering menonton tanpa suara, jadi subtitle adalah jalannya cerita. Gaya yang dipakai di sini adalah kata per kata, satu kata menyala saat diucapkan, seperti subtitle TikTok.

## 1. Dari SRT ke ASS

FFmpeg membakar SRT langsung, tapi SRT tidak punya gaya kata per kata. Untuk itu pakai ASS. Ubah SRT jadi ASS dengan pysubs2:

```bash
pip install pysubs2
```

```python
import pysubs2
subs = pysubs2.load("transkrip.srt")
subs.save("subtitle.ass")
```

Perintah di atas memakai API dari README resmi pysubs2 dan belum diuji di VM ini karena paket belum terpasang, lihat TESTED.md. Bila tidak mau memasang paket, tulis ASS langsung dengan pola di bawah ini.

## 2. Struktur berkas ASS

Berkas ASS punya tiga bagian: Script Info, Styles, dan Events. Contoh nyata dari `examples/contoh.ass` di repo ini, yang teruji dibakar ke video:

```text
[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
ScaledBorderAndShadow: yes
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Kata,DejaVu Sans,64,&H00FFFFFF,&H0000FFFF,&H80000000,&H00000000,-1,0,0,0,100,100,0,0,1,3,0,2,80,80,320,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
Dialogue: 0,0:00:01.00,0:00:04.00,Kata,,0,0,0,,{\kf60}Tiga {\kf50}detik {\kf50}ini {\kf60}menentukan {\kf60}apakah {\kf50}kamu {\kf50}lanjut.
Dialogue: 0,0:00:05.00,0:00:08.00,Kata,,0,0,0,,{\kf60}Ini {\kf50}cara {\kf60}cepat {\kf50}potong {\kf50}video {\kf50}panjang.
```

Tag `\kf60` berarti kata itu menyala selama 60 sentidetik. SecondaryColour `&H0000FFFF&` adalah warna kuning untuk kata yang sedang aktif. Alignment 2 berarti rata tengah bawah. MarginV 320 mengangkat subtitle dari tepi bawah supaya tidak tertutup tombol platform.

## 3. Bakar ASS ke video

```bash
ffmpeg -i klip-vertikal.mp4 -vf "ass=contoh.ass" -c:a copy klip-subtitle.mp4
```

Hasil nyata di VM ini: `klip-subtitle.mp4` 829487 byte dari `klip-vertikal.mp4` 563897 byte, durasi tetap 15.0 detik, decode penuh ke null lolos tanpa error. Perintah ini memakai libass, pustaka renderer subtitle yang terverifikasi di CURATION.md.

## 4. Warna dan keterbacaan

- Teks putih dengan outline hitam tebal adalah pasangan paling aman di semua latar. Jangan teks tipis tanpa outline.
- Kata aktif boleh kuning atau warna merek, tapi hanya satu warna aksen per video. Dua warna aksen membuat subtitle terlihat seperti iklan.
- Ukuran font 56 sampai 72 pada kanvas 1080x1920. Di bawah 48 susah dibaca di HP kecil, di atas 80 menutup wajah.
- Maksimal dua baris per subtitle. Bila satu kalimat butuh tiga baris, pecah kalimatnya di SRT sebelum dibakar.
- Satu kata per sorotan, jangan satu kalimat penuh menyala sekaligus. Itu bukan kata per kata, itu teks biasa.

## 5. Posisi di kanvas vertikal

- Subtitle di sepertiga bawah, MarginV 300 sampai 360 pada kanvas 1080x1920.
- Jaga teks minimal 150 piksel dari tepi bawah dan 120 piksel dari tepi kanan. Di sana ada tombol dan caption bawaan platform.
- Jangan letak subtitle di tengah wajah. Bila pembicara di tengah bawah, naikkan MarginV sampai subtitle berada di bawah dagu, bukan menutup mulut.
- Periksa frame tengah klip setelah dibakar. Bila satu kata terpotong tepi, kecilkan font atau pecah barisnya, jangan geser ke luar zona aman.

## 6. Alternatif tool khusus

Repo kecil `glenwrhodes/KillerSubtitles` menghasilkan subtitle gaya TikTok dari transkrip Whisper dan membakarnya dengan garis tepi tebal. Repo ini terverifikasi ada, MIT, push terakhir 21 Juli 2026, tapi hanya 5 stars dan belum diuji di VM ini. Pakai sebagai referensi gaya, bukan sebagai dependensi utama. Jalur utama tetap ASS dan FFmpeg seperti di atas, karena sudah teruji di VM ini.
