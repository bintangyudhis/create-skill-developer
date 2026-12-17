# Hasil Tes

Tes dijalankan di VM ini pada 2026-12-13 dengan FFmpeg 8.1.2 dan Whisper openai-whisper. Video sampel dibuat sendiri dari lavfi, bukan unduhan. Semua angka dan output di bawah adalah hasil nyata, bukan perkiraan.

## Video sampel

Perintah:

```bash
bash examples/scripts/make-sample.sh
```

Isi skrip:

```bash
ffmpeg -f lavfi -i testsrc=duration=30:size=1280x720:rate=30 -f lavfi -i "sine=frequency=440:duration=30" -c:v libx264 -crf 18 -preset veryfast -c:a aac -b:a 128k -shortest panjang.mp4
```

Hasil: `panjang.mp4` 872482 byte, durasi 30.0 detik, 1280x720, 30 fps, video h264, audio aac.

## Tes yang dijalankan dan lolos

### Potong klip 15 detik dari tengah

Perintah:

```bash
ffmpeg -ss 5 -i panjang.mp4 -t 15 -c:v libx264 -crf 18 -preset veryfast -c:a aac klip.mp4
```

Hasil: `klip.mp4` 407366 byte, durasi 15.0 detik, 1280x720.

### Reframe crop tengah ke vertikal 1080x1920

Perintah:

```bash
ffmpeg -i klip.mp4 -vf "crop=405:720:437:0,scale=1080:1920:flags=lanczos" -c:a copy klip-vertikal.mp4
```

Hasil: `klip-vertikal.mp4` 563897 byte, durasi 15.0 detik, 1080x1920.

### Reframe latar blur ke vertikal 1080x1920

Perintah:

```bash
ffmpeg -i klip.mp4 -vf "split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,gblur=sigma=40[bg];[b]scale=1080:-2[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2" -c:a copy klip-blur.mp4
```

Hasil: `klip-blur.mp4` 1063046 byte, durasi 15.0 detik, 1080x1920. Hampir dua kali lipat crop tengah karena latar blur menyimpan detail di seluruh kanvas.

### Bakar subtitle ASS kata per kata

Berkas `examples/contoh.ass` berisi dua baris subtitle dengan tag karaoke `\kf`. Perintah:

```bash
ffmpeg -i klip-vertikal.mp4 -vf "ass=contoh.ass" -c:a copy klip-subtitle.mp4
```

Hasil: `klip-subtitle.mp4` 829487 byte, durasi 15.0 detik. Decode penuh ke null lolos tanpa error, jadi berkas bisa diputar sampai habis.

### Teks hook drawtext di 3 detik pertama

Perintah:

```bash
ffmpeg -i klip-vertikal.mp4 -vf "drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:text='3 DETIK INI MENENTUKAN':fontsize=72:fontcolor=white:borderw=5:bordercolor=black:x=(w-text_w)/2:y=200:enable='between(t,0,3)'" -c:a copy klip-hook.mp4
```

Hasil: `klip-hook.mp4` 590855 byte, durasi 15.0 detik. Font DejaVu Sans Bold ditemukan lewat `fc-list`.

### Ekspor TikTok dengan loudnorm

Perintah:

```bash
ffmpeg -i klip-subtitle.mp4 -c:v libx264 -profile:v high -pix_fmt yuv420p -crf 20 -preset medium -c:a aac -b:a 128k -ar 48000 -af loudnorm=I=-14:TP=-1.0:LRA=11 -movflags +faststart tiktok.mp4
```

Hasil: `tiktok.mp4` 1110572 byte, durasi 15.1 detik, 1080x1920, video h264, audio aac. Durasi bertambah 0.1 detik karena loudnorm satu lintasan. Decode penuh ke null lolos tanpa error.

### Skor momen dari transkrip contoh

Perintah:

```bash
python3 examples/scripts/score-moments.py examples/contoh-transkrip.srt
```

Hasil: 5 segmen diberi skor. Segmen tertinggi 8 poin pada detik 5.0 sampai 9.0, kalimat "Kenapa 90 persen video gagal di tiga detik pertama?" dengan alasan pertanyaan +3, angka +2, emosi gagal +2, rasa ingin tahu kenapa +1. Segmen terendah 0 poin pada detik 1.0 sampai 4.0, sapaan pembuka. Lihat `examples/before-after.md` untuk tabel lengkap.

### Whisper model tiny pada audio sine

Perintah:

```bash
ffmpeg -i panjang.mp4 -vn -ac 1 -ar 16000 audio16k.wav
~/.local/bin/whisper audio16k.wav --model tiny --language id --output_format all --output_dir whisper-out2 --fp16 False --verbose True
```

Hasil: exit code 0, berkas JSON, SRT, TSV, TXT, dan VTT terbentuk. Isi JSON `{"text": "", "segments": [], "language": "id"}`. SRT 0 byte dan TXT 0 byte. Audio sumber adalah nada sine 440 Hz murni selama 30 detik tanpa ucapan, jadi hasil kosong itu wajar. Catatan jujur: repo ai-video-editing mendapat halusinasi "Mereka" pada nada sine 10 detik yang sama dengan model tiny. Hasil di repo ini berbeda, kosong, bukan "Mereka". Perbedaan ini menunjukkan keluaran Whisper pada audio non-ucapan tidak stabil dan tidak bisa diandalkan. Akurasi pada ucapan manusia nyata belum teruji di VM ini karena tidak ada sampel ucapan.

### yt-dlp versi dan ambil metadata

Perintah:

```bash
pip install --quiet --target=/tmp/ytdlp yt-dlp
PYTHONPATH=/tmp/ytdlp python3 -m yt_dlp --version
PYTHONPATH=/tmp/ytdlp python3 -m yt_dlp --no-playlist --get-title --get-duration "https://www.youtube.com/watch?v=aqz-KE-bpKQ"
```

Hasil: versi `2026.12.06`. Ambil metadata berhasil: judul "Big Buck Bunny 60fps 4K - Official Blender Foundation Short Film", durasi 10:35. Ada peringatan "No supported JavaScript runtime could be found", jadi sebagian format YouTube bisa hilang tanpa JS runtime. Video tidak diunduh dalam tes ini.

## Tes yang belum dijalankan (untested)

- faster-whisper, whisper.cpp, PySceneDetect, auto-editor, MoviePy, dan pysubs2: belum dipasang di VM ini. Perintah di skill memakai sintaks dari README resmi tiap tool, tapi belum dibuktikan jalan di VM ini.
- Transkripsi Whisper pada ucapan manusia nyata: belum ada sampel ucapan di VM ini. Tes di atas hanya membuktikan CLI jalan dan berkas output terbentuk. Model `base` sudah ada di cache VM ini, tapi belum dipakai untuk transkripsi di repo ini.
- Unduhan video dengan yt-dlp: hanya ambil metadata yang teruji. Unduhan berkas belum diuji. `pip install --user yt-dlp` gagal menaruh modul di sys.path Python sistem, jadi pemasangan memakai `--target=/tmp/ytdlp` dan `PYTHONPATH`.
- Preset ekspor Reels dan Shorts di skill `ekspor-shorts`: perintah FFmpeg di dalamnya memakai filter dan encoder yang sama dengan preset TikTok yang teruji di atas, tapi tiap preset belum dijalankan ujung ke ujung sebagai satu perintah.
- Perintah `claude mcp add` untuk tiga MCP di folder `mcp/`: tidak ada `claude` di VM ini, jadi belum bisa diuji. Skill di repo ini adalah skill berkas, bukan server MCP.
- Alur penuh ujung ke ujung dari video panjang nyata sampai klip final: tiap langkah teruji terpisah dengan video sampel buatan sendiri, tapi belum ada video panjang nyata dengan ucapan manusia yang diproses dari transkrip sampai ekspor dalam satu alur.
