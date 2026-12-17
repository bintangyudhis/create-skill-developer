# Panduan Setup

Cara pasang skill di repo ini ke agen AI dan tool yang dibutuhkan beserta cara memasangnya.

## Pasang skill ke Claude Code

Salin folder skill ke `~/.claude/skills/`:

```bash
mkdir -p ~/.claude/skills
cp -r skills/transkripsi-panjang ~/.claude/skills/
cp -r skills/deteksi-momen ~/.claude/skills/
cp -r skills/reframe-vertikal ~/.claude/skills/
cp -r skills/subtitle-animasi ~/.claude/skills/
cp -r skills/hook-judul ~/.claude/skills/
cp -r skills/ekspor-shorts ~/.claude/skills/
```

Claude Code membaca `SKILL.md` beserta frontmatter `name` dan `description` di tiap folder. Skill aktif saat deskripsinya cocok dengan permintaan pengguna.

## Pasang skill ke Cursor

Salin folder skill ke `.cursor/rules/` di proyekmu:

```bash
mkdir -p .cursor/rules
cp -r skills/reframe-vertikal .cursor/rules/
```

Atau salin isi `SKILL.md` jadi satu berkas rule. Untuk agen lain yang memakai format skill yang sama, salin foldernya apa adanya.

## Pasang MCP

Tiga MCP di folder `mcp/` dipasang lewat perintah `claude mcp add` atau berkas konfigurasi MCP agenmu. Detail tiap server ada di berkasnya masing-masing. Perintah `claude mcp add` untuk ketiganya masih untested di VM ini karena `claude` tidak terpasang di sini.

## Tool yang dibutuhkan

| Tool | Untuk | Cara pasang | Status tes di VM ini |
|---|---|---|---|
| FFmpeg 8.1 | Semua operasi video dan audio | `sudo apt-get install ffmpeg` | Teruji, lihat TESTED.md |
| Whisper openai-whisper | Transkripsi ke SRT | `pip install openai-whisper`, butuh Python 3.9 atau lebih baru | Teruji jalan, transkrip kosong pada audio sine, lihat TESTED.md |
| faster-whisper | Transkripsi lebih cepat, tanpa PyTorch | `pip install faster-whisper` | untested, belum dipasang di VM ini |
| whisper.cpp | Transkripsi lokal berbasis C++, ringan | Unduh biner release dari ggml-org/whisper.cpp | untested, belum dipasang di VM ini |
| PySceneDetect | Deteksi perubahan adegan | `pip install scenedetect` | untested, belum dipasang di VM ini |
| auto-editor | Potong otomatis berbasis audio dan gerak | `pip install auto-editor` | untested, belum dipasang di VM ini |
| yt-dlp | Unduh video milik sendiri atau berlisensi bebas | `pip install --target=/tmp/ytdlp yt-dlp`, lalu `PYTHONPATH=/tmp/ytdlp` | Teruji versi 2026.12.06 dan ambil metadata, unduhan belum diuji |
| Python 3.12 | Skrip `score-moments.py` | Sudah ada di VM ini | Teruji, lihat TESTED.md |
| Font DejaVu Sans Bold | Teks drawtext dan subtitle ASS | Sudah ada di `/usr/share/fonts/truetype/dejavu/` di VM ini | Teruji lewat perintah drawtext dan bakar ASS |

## Cek instalasi

```bash
ffmpeg -version | head -1
ffprobe -version | head -1
~/.local/bin/whisper --help | head -3
fc-list | grep -i dejavu | head -3
python3 examples/scripts/score-moments.py examples/contoh-transkrip.srt | head -2
```

Hasil yang diharapkan di VM ini: FFmpeg 8.1.2, ffprobe tersedia, whisper menampilkan bantuan, tiga berkas font DejaVu tampil, dan segmen 8 poin tampil paling atas.

## Catatan lingkungan

- Whisper di VM ini adalah symlink ke tool uv di `~/.local/bin/whisper`. Bila `whisper` tidak ditemukan di PATH, pakai alamat lengkap itu.
- Model Whisper `tiny` dan `base` sudah ada di cache VM ini (`~/.cache/whisper/`). Model pertama yang dipakai mengunduh berkas puluhan sampai ratusan MB, jadi siapkan koneksi dan ruang disk.
- yt-dlp di VM ini terpasang lewat `pip install --target=/tmp/ytdlp` karena `pip install --user` gagal menaruh modul di sys.path Python sistem. Lihat TESTED.md. Tanpa JS runtime, yt-dlp memberi peringatan dan sebagian format YouTube bisa hilang.
- Remotion tidak bisa render di VM ini. Chrome di sini terikat kebijakan VM dan mati saat dijalankan langsung. Jalur render yang terbukti di VM ini adalah FFmpeg 8.1.
