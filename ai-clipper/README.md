# ai-clipper

Skill mengubah video panjang jadi klip pendek vertikal untuk TikTok, Reels, dan Shorts: transkripsi Whisper, deteksi momen menarik dari transkrip, reframe 9:16 dengan FFmpeg, subtitle animasi kata per kata, hook dan judul yang jujur, dan preset ekspor tiap platform. Semua perintah contoh memakai FFmpeg 8.1 dan diuji nyata di VM ini. Lihat `TESTED.md` untuk angka hasil tes.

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
cp -r skills/transkripsi-panjang ~/.claude/skills/
cp -r skills/deteksi-momen ~/.claude/skills/
cp -r skills/reframe-vertikal ~/.claude/skills/
cp -r skills/subtitle-animasi ~/.claude/skills/
```

Untuk Cursor, salin ke `.cursor/rules/` di proyekmu. Detail lengkap ada di `setup.md`.

3. Buat video uji 30 detik dari lavfi dan potong klip 15 detik dari tengahnya:

```bash
bash examples/scripts/make-sample.sh
ffmpeg -ss 5 -i panjang.mp4 -t 15 -c:v libx264 -crf 18 -preset veryfast -c:a aac klip.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 klip.mp4
```

Hasil di VM ini: `klip.mp4` berdurasi 15.0 detik, 407366 byte, dari sumber 30.0 detik 872482 byte. Lihat `examples/before-after.md` untuk semua angka sebelum dan sesudah.

4. Ubah klip jadi vertikal 1080x1920 dengan latar blur:

```bash
ffmpeg -i klip.mp4 -vf "split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,gblur=sigma=40[bg];[b]scale=1080:-2[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2" -c:a copy klip-blur.mp4
```

5. Skor momen dari transkrip contoh dan ambil yang tertinggi:

```bash
python3 examples/scripts/score-moments.py examples/contoh-transkrip.srt
```

Hasil di VM ini: segmen detik 5.0 sampai 9.0 mendapat 8 poin, tertinggi dari 5 segmen. Lihat skill `deteksi-momen` untuk arti tiap poin.

## Isi repo

| Folder | Isi |
|---|---|
| `skills/transkripsi-panjang` | Whisper, faster-whisper, dan whisper.cpp untuk video panjang |
| `skills/deteksi-momen` | Skor momen dari transkrip, deteksi jeda dan adegan |
| `skills/reframe-vertikal` | Crop tengah dan latar blur 16:9 ke 9:16 |
| `skills/subtitle-animasi` | Subtitle kata per kata gaya TikTok, format ASS dan karaoke |
| `skills/hook-judul` | Hook 3 detik pertama dan judul klip yang jujur |
| `skills/ekspor-shorts` | Preset TikTok, Reels, dan Shorts: resolusi, durasi, bitrate |
| `mcp/ffmpeg-skill.md` | Skill dan MCP FFmpeg 41 tool dari kajisho5 |
| `mcp/kinocut-mcp.md` | MCP server edit video KinoCut |
| `mcp/ffmpeg-mcp.md` | MCP server FFmpeg dari video-creator |
| `examples/scripts` | Skrip `make-sample.sh` dan `score-moments.py` |
| `examples/contoh-transkrip.srt` | Transkrip contoh yang dipakai tes skor momen |
| `examples/contoh.ass` | Subtitle ASS kata per kata yang dipakai tes bakar subtitle |
| `examples/before-after.md` | Angka nyata sebelum dan sesudah tiap operasi contoh |
| `setup.md` | Cara pasang skill dan tool yang dibutuhkan |
| `CURATION.md` | Skor tiap sumber: stars, lisensi, aktivitas, hasil baca kode |
| `TESTED.md` | Hasil tes yang benar-benar dijalankan di VM ini |

## Alur kerja singkat

Video panjang masuk, klip pendek keluar. Urutannya:

1. Transkripsi video dengan Whisper, hasilnya SRT.
2. Skor tiap segmen SRT dengan `score-moments.py`, ambil 1 sampai 3 momen terbaik.
3. Potong tiap momen, mulai 0,5 detik sebelum momen dan akhiri 0,5 detik sesudahnya.
4. Reframe ke 1080x1920, crop tengah bila subjek di tengah, latar blur bila tepi layar penting.
5. Bakar subtitle kata per kata dari SRT yang sama.
6. Tulis hook 3 detik pertama dari kalimat momen itu sendiri, bukan kalimat baru yang mengada-ada.
7. Ekspor dengan preset platform tujuan dan periksa berkas akhir sebelum diunggah.

## Aturan yang mengikat repo ini

- Jangan salin buta. Sumber luar dirujuk lewat link dan commit hash terpin di `CURATION.md`.
- Judul dan hook klip dilarang clickbait palsu: janji di judul harus ada di isi klip. Harga, diskon, testimoni, dan angka hasil harus dari sumber nyata. Lihat skill `hook-judul`.
- Klip hanya memakai materi yang kamu punya haknya. Mengunduh video orang lain lalu memotongnya tanpa izin bukan kerja clipper, itu pelanggaran hak cipta. yt-dlp di repo ini hanya untuk video milikmu sendiri atau yang lisensinya mengizinkan.
- Video polos statis tanpa gerak dilarang dikirim sebagai hasil jadi. Klip harus berisi momen nyata dari video sumber.
- Remotion tidak bisa render di VM ini. Jalur render yang terbukti di VM ini adalah FFmpeg.

## Lisensi

Karya sendiri di repo ini memakai lisensi MIT, lihat `LICENSE`. Sumber luar tetap memakai lisensi dan atribusi aslinya, lihat `CURATION.md`.
