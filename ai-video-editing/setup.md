# Panduan Setup

Cara pasang skill di repo ini ke agen AI dan tool yang dibutuhkan beserta cara memasangnya.

## Pasang skill ke Claude Code

Salin folder skill ke `~/.claude/skills/`:

```bash
mkdir -p ~/.claude/skills
cp -r skills/ffmpeg-dasar ~/.claude/skills/
cp -r skills/subtitle-transkripsi ~/.claude/skills/
cp -r skills/potong-otomatis ~/.claude/skills/
cp -r skills/color-audio ~/.claude/skills/
cp -r skills/render-ekspor ~/.claude/skills/
cp -r skills/klip-gameplay ~/.claude/skills/
cp -r skills/video-affiliate ~/.claude/skills/
cp -r skills/gerbang-kualitas-video ~/.claude/skills/
cp -r skills/motion-graphics-remotion ~/.claude/skills/
```

Claude Code membaca `SKILL.md` beserta frontmatter `name` dan `description` di tiap folder. Skill aktif saat deskripsinya cocok dengan permintaan pengguna.

## Pasang skill ke Cursor

Salin folder skill ke `.cursor/rules/` di proyekmu:

```bash
mkdir -p .cursor/rules
cp -r skills/ffmpeg-dasar .cursor/rules/
```

Atau salin isi `SKILL.md` jadi satu berkas rule. Untuk agen lain yang memakai format skill yang sama, salin foldernya apa adanya.

## Tool yang dibutuhkan

| Tool | Untuk | Cara pasang | Status tes di VM ini |
|---|---|---|---|
| FFmpeg 8.1 | Semua operasi video dan audio | `sudo apt-get install ffmpeg` | Teruji, lihat TESTED.md |
| Whisper openai-whisper | Transkripsi ke SRT | `pip install openai-whisper`, butuh Python 3.9 atau lebih baru | Teruji jalan, model tiny 72.1 MB terunduh |
| faster-whisper | Transkripsi lebih cepat, tanpa PyTorch | `pip install faster-whisper` | untested, belum dipasang di VM ini |
| whisper.cpp | Transkripsi lokal berbasis C++, ringan | Unduh biner release dari ggml-org/whisper.cpp | untested, belum dipasang di VM ini |
| PySceneDetect | Deteksi perubahan adegan | `pip install scenedetect` | untested, belum dipasang di VM ini |
| auto-editor | Potong otomatis berbasis audio dan gerak | `pip install auto-editor` | untested, belum dipasang di VM ini |
| MoviePy | Edit video lewat Python | `pip install moviepy` | untested, belum dipasang di VM ini |
| Node.js 18 atau lebih baru dan npm | Proyek Remotion | `node --version` untuk cek | untested, Remotion tidak bisa render di VM ini |
| Font DejaVu Sans Bold | Teks drawtext FFmpeg | Sudah ada di `/usr/share/fonts/truetype/dejavu/` di VM ini | Teruji lewat perintah drawtext |

## Cek instalasi

```bash
ffmpeg -version | head -1
ffprobe -version | head -1
whisper --help | head -3
fc-list | grep -i dejavu | head -3
```

Hasil yang diharapkan di VM ini: FFmpeg 8.1.2, ffprobe tersedia, whisper menampilkan bantuan, dan tiga berkas font DejaVu tampil.

## Catatan lingkungan

- Remotion tidak bisa render di VM ini. Chrome di sini terikat kebijakan VM dan mati saat dijalankan langsung, dan unduhan Chromium standar gagal. Tulis proyek Remotion sampai lengkap, lalu render di laptop atau VPS. Jalur render yang terbukti di VM ini adalah FFmpeg 8.1.
- Whisper model `base` sudah ada di cache VM ini (`~/.cache/whisper/base.pt`). Model `tiny` terunduh saat tes di repo ini. Model pertama yang dipakai mengunduh berkas puluhan sampai ratusan MB, jadi siapkan koneksi dan ruang disk.
- Perintah `whisper` di VM ini adalah symlink ke tool uv di `~/.local/bin/whisper`. Bila `whisper` tidak ditemukan, cek symlink itu dulu sebelum memasang ulang.
