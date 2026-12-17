# ai-video-editing

Skill editing video untuk agen AI: FFmpeg, subtitle dan transkripsi Whisper, potong otomatis, koreksi warna dan audio, preset ekspor YouTube TikTok Reels, klip gameplay, video affiliate, gerbang kualitas, dan motion graphics Remotion. Semua perintah contoh memakai FFmpeg 8.1 dan diuji nyata di VM ini. Lihat `TESTED.md` untuk angka hasil tes.

Dikurasi Yudhis (bintangyudhis). Lihat `CURATION.md` untuk skor dan bukti tiap sumber.

## Mulai dalam 5 menit

1. Pasang FFmpeg. Ubuntu atau Debian:

```bash
sudo apt-get install ffmpeg
ffmpeg -version
```

2. Salin skill yang kamu butuhkan ke folder skill agenmu. Contoh Claude Code:

```bash
mkdir -p ~/.claude/skills
cp -r skills/ffmpeg-dasar ~/.claude/skills/
cp -r skills/subtitle-transkripsi ~/.claude/skills/
```

Untuk Cursor, salin ke `.cursor/rules/` di proyekmu. Detail lengkap ada di `setup.md`.

3. Buat video uji dari lavfi dan potong 4 detik di tengahnya:

```bash
bash examples/scripts/make-sample.sh
ffmpeg -ss 2 -i sampel.mp4 -t 4 -c:v libx264 -crf 18 -preset veryfast -c:a aac potong.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 potong.mp4
```

Hasil di VM ini: `potong.mp4` berdurasi 4.0 detik, 100824 byte, dari sumber 10.0 detik 297227 byte. Lihat `examples/before-after.md` untuk semua angka sebelum dan sesudah.

4. Bakar subtitle contoh ke video:

```bash
ffmpeg -i sampel.mp4 -vf "subtitles=examples/contoh.srt" -c:a copy bercaption.mp4
```

5. Sebelum video apa pun dikirim, jalankan skill `gerbang-kualitas-video` dan laporkan checklistnya apa adanya.

## Isi repo

| Folder | Isi |
|---|---|
| `skills/ffmpeg-dasar` | Potong, gabung, resize, konversi, kompresi dengan FFmpeg |
| `skills/subtitle-transkripsi` | Whisper dan faster-whisper, SRT dan VTT, sinkronisasi subtitle |
| `skills/potong-otomatis` | Deteksi jeda, deteksi adegan, potong berbasis transkrip |
| `skills/color-audio` | Koreksi warna dasar, normalisasi loudness, denoise |
| `skills/render-ekspor` | Preset YouTube, TikTok, dan Reels, CRF dan bitrate |
| `skills/klip-gameplay` | Edit klip gameplay FPS jadi video vertikal TikTok |
| `skills/video-affiliate` | Video affiliate bentuk pendek dan aturan kejujuran klaim |
| `skills/gerbang-kualitas-video` | Gerbang kualitas wajib sebelum video dikirim |
| `skills/motion-graphics-remotion` | Motion graphics Remotion, plus catatan jujur soal render |
| `examples/scripts` | Skrip `make-sample.sh` dan `jumpcut.sh` |
| `examples/contoh.srt` | Subtitle contoh yang dipakai di tes bakar subtitle |
| `examples/before-after.md` | Angka nyata sebelum dan sesudah tiap operasi contoh |
| `setup.md` | Cara pasang skill dan tool yang dibutuhkan |
| `CURATION.md` | Skor tiap sumber: stars, lisensi, aktivitas, hasil baca kode |
| `TESTED.md` | Hasil tes yang benar-benar dijalankan di VM ini |

## Aturan yang mengikat repo ini

- Jangan salin buta. Sumber luar dirujuk lewat link dan commit hash terpin di `CURATION.md`.
- Video polos statis dilarang dikirim sebagai hasil jadi. Lihat skill `gerbang-kualitas-video`.
- Video affiliate dilarang memuat klaim palsu: harga, diskon, testimoni, dan angka hasil harus dari sumber nyata. Lihat skill `video-affiliate`.
- Remotion tidak bisa render di VM ini. Jalur render yang terbukti di VM ini adalah FFmpeg. Lihat skill `motion-graphics-remotion`.

## Lisensi

Karya sendiri di repo ini memakai lisensi MIT, lihat `LICENSE`. Sumber luar tetap memakai lisensi dan atribusi aslinya, lihat `CURATION.md`.
