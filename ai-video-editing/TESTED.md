# Hasil Tes

Tes dijalankan di VM ini pada 2026-12-13 dengan FFmpeg 8.1.2 dan Whisper openai-whisper. Video sampel dibuat sendiri dari lavfi, bukan unduhan. Semua angka dan output di bawah adalah hasil nyata, bukan perkiraan.

## Video sampel

Perintah:

```bash
ffmpeg -f lavfi -i testsrc=duration=10:size=1280x720:rate=30 -f lavfi -i "sine=frequency=440:duration=10" -c:v libx264 -crf 18 -preset veryfast -c:a aac -b:a 128k -shortest sampel.mp4
```

Hasil: `sampel.mp4` 297227 byte, durasi 10.0 detik, 1280x720, 30 fps, video h264, audio aac. Skrip yang sama ada di `examples/scripts/make-sample.sh`.

Video kedua `sampel-jeda.mp4` dibuat dengan pola audio yang sama, tapi senyap di detik 4 sampai 6. Ukurannya 261769 byte.

## Tes yang dijalankan dan lolos

### Potong 4 detik

Perintah:

```bash
ffmpeg -ss 2 -i sampel.mp4 -t 4 -c:v libx264 -crf 18 -preset veryfast -c:a aac potong.mp4
```

Hasil: `potong.mp4` 100824 byte, durasi 4.0 detik, 1280x720.

### Gabung dua salinan

Perintah:

```bash
printf 'file sampel.mp4\nfile sampel.mp4\n' > gabung.txt
ffmpeg -f concat -safe 0 -i gabung.txt -c copy gabung.mp4
```

Hasil: `gabung.mp4` 593205 byte, durasi 20.02 detik.

### Reframe ke vertikal 1080x1920

Perintah:

```bash
ffmpeg -i sampel.mp4 -vf "crop=405:720:437:0,scale=1080:1920:flags=lanczos" -c:a copy vertikal.mp4
```

Hasil: `vertikal.mp4` 378419 byte, durasi 10.0 detik, 1080x1920.

### Kompresi CRF 28

Perintah:

```bash
ffmpeg -i sampel.mp4 -vf scale=1280:720 -c:v libx264 -crf 28 -preset veryfast -c:a aac -b:a 96k kompres.mp4
```

Hasil: `kompres.mp4` 224470 byte, durasi 10.0 detik. Sekitar 24 persen lebih kecil dari sumber 297227 byte pada resolusi yang sama.

### Konversi ke WebM VP9

Perintah:

```bash
ffmpeg -i sampel.mp4 -c:v libvpx-vp9 -crf 30 -b:v 0 -c:a libopus -b:a 96k sampel.webm
```

Hasil: `sampel.webm` 387703 byte, durasi 10.02 detik.

### Ubah kecepatan 1.25x

Perintah:

```bash
ffmpeg -i sampel.mp4 -vf "setpts=0.8*PTS" -af "atempo=1.25" -c:v libx264 -crf 18 -preset veryfast cepat.mp4
```

Hasil: `cepat.mp4` 252294 byte, durasi 8.03 detik.

### Koreksi warna dasar

Perintah:

```bash
ffmpeg -i sampel.mp4 -vf "eq=contrast=1.06:saturation=1.12:brightness=0.01" -c:v libx264 -crf 18 -preset veryfast -c:a copy grade.mp4
```

Hasil: `grade.mp4` 322777 byte, durasi 10.0 detik.

### Denoise audio

Perintah:

```bash
ffmpeg -i sampel.mp4 -af "afftdn=nf=-25" -c:v copy denoise.mp4
```

Hasil: `denoise.mp4` 226011 byte, durasi 10.0 detik. Video disalin tanpa re-encode, hanya audio diproses.

### Teks drawtext

Perintah:

```bash
ffmpeg -i sampel.mp4 -vf "drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:text='ACE':fontsize=90:fontcolor=white:borderw=4:bordercolor=black:x=(w-text_w)/2:y=120:enable='between(t,0.1,1.1)'" -c:a copy teks.mp4
```

Hasil: `teks.mp4` 293244 byte, durasi 10.0 detik. Font DejaVu Sans Bold ditemukan lewat `fc-list`.

### Deteksi jeda

Perintah:

```bash
ffmpeg -i sampel-jeda.mp4 -af silencedetect=noise=-30dB:d=0.5 -f null -
```

Hasil: `silence_start: 4` dan `silence_end: 6.000023`, durasi jeda 2.000023 detik. Persis sama dengan jeda yang dibuat di video sampel.

### Normalisasi loudness

Perintah:

```bash
ffmpeg -i sampel.mp4 -af loudnorm=I=-14:TP=-1.0:LRA=11:print_format=json -f null -
```

Hasil ukur: input true peak -14.46, output integrated loudness -14.05 LUFS, output true peak -6.67, tipe normalisasi dynamic, target offset 0.05.

### Deteksi adegan

Perintah:

```bash
ffmpeg -i sampel.mp4 -vf "select='gt(scene,0.4)',showinfo" -f null -
```

Hasil: 2 baris showinfo, artinya 2 perubahan adegan terdeteksi pada pola testsrc.

### Bakar subtitle

Berkas `examples/contoh.srt` berisi dua baris subtitle contoh. Perintah:

```bash
ffmpeg -i sampel.mp4 -vf "subtitles=contoh.srt:force_style='FontName=DejaVu Sans,FontSize=28,PrimaryColour=&HFFFFFF&,OutlineColour=&H80000000&,BorderStyle=1,Outline=2'" -c:a copy bercaption.mp4
```

Hasil: `bercaption.mp4` 328610 byte, durasi 10.0 detik. Decode penuh ke null lolos tanpa error, jadi berkas bisa diputar sampai habis.

### Ekstrak frame dan lembar kontak

Perintah:

```bash
ffmpeg -ss 0.5 -i sampel.mp4 -frames:v 1 frame-awal.png
ffmpeg -i sampel.mp4 -vf "fps=1/2,scale=270:480,tile=4x4" -frames:v 1 lembar-kontak.png
```

Hasil: `frame-awal.png` 48018 byte dan `lembar-kontak.png` 72345 byte.

### Whisper model tiny

Perintah:

```bash
ffmpeg -i sampel.mp4 -vn -ac 1 -ar 16000 audio16k.wav
whisper audio16k.wav --model tiny --language id --output_format srt --output_dir whisper-out --fp16 False
```

Hasil: model tiny 72.1 MB terunduh dan transkripsi jalan sampai selesai dengan exit code 0. Berkas `audio16k.srt` terbentuk, 160 byte, berisi 4 segmen yang semuanya berbunyi "Mereka" pada rentang 00:00 sampai 00:10. Audio sumber adalah nada sine 440 Hz murni tanpa ucapan, jadi kata itu adalah halusinasi model pada audio non-ucapan, bukan transkripsi yang benar. Ini bukti jujur bahwa CLI dan alur SRT bekerja, tapi akurasi pada ucapan nyata belum teruji di VM ini karena tidak ada sampel ucapan.

## Tes yang belum dijalankan (untested)

- faster-whisper, whisper.cpp, PySceneDetect, auto-editor, dan MoviePy: belum dipasang di VM ini. Python 3.12.3 tersedia, tapi `import scenedetect` dan `import moviepy` gagal karena paket belum terpasang, dan biner `auto-editor` tidak ditemukan. Perintah di skill memakai sintaks dari README resmi tiap tool, tapi belum dibuktikan jalan di VM ini.
- Transkripsi Whisper pada ucapan manusia nyata: belum ada sampel ucapan di VM ini. Tes di atas hanya membuktikan CLI jalan dan SRT terbentuk. Model `base` sudah ada di cache VM ini, tapi belum dipakai untuk transkripsi di repo ini.
- Perintah `claude mcp add` untuk skill MCP: tidak ada MCP video editing yang terverifikasi di repo ini. Skill di repo ini adalah skill berkas, bukan server MCP.
- Remotion: tidak dirender di VM ini. Chrome di sini terikat kebijakan VM dan mati saat dijalankan langsung. Proyek Remotion hanya ditulis, render dilakukan di laptop atau VPS.
- Preset ekspor YouTube, TikTok, dan Reels di skill `render-ekspor`: perintah FFmpeg di dalamnya memakai filter dan encoder yang sama dengan yang teruji di atas, tapi tiap preset belum dijalankan ujung ke ujung sebagai satu perintah.
- Skrip `examples/scripts/jumpcut.sh`: logika silencedetect di dalamnya sama dengan perintah yang teruji di atas, tapi skrip itu sendiri belum dijalankan ujung ke ujung.
