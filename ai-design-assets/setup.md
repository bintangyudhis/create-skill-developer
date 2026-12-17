# Pasang skill

Skill di repo ini berupa folder `skills/<nama-skill>` berisi satu berkas `SKILL.md`. Tidak ada proses build dan tidak ada dependensi yang wajib dipasang.

## Claude Code

Salin folder skill yang kamu butuhkan ke `~/.claude/skills/`:

```bash
mkdir -p ~/.claude/skills
cp -r skills/ikon-open-source ~/.claude/skills/
cp -r skills/aset-web-cepat ~/.claude/skills/
cp -r skills/prompt-gambar-konsisten ~/.claude/skills/
cp -r skills/logo-sederhana ~/.claude/skills/
cp -r skills/motion-ui ~/.claude/skills/
```

Tutup dan buka lagi Claude Code, lalu minta agen memakai skill itu. Contoh: "pakai skill ikon-open-source untuk mengganti semua ikon di halaman ini".

## Cursor

Salin folder skill ke `.cursor/rules/` di proyekmu, atau salin isi `SKILL.md` menjadi satu berkas rule. Contoh:

```bash
mkdir -p .cursor/rules
cp -r skills/ikon-open-source .cursor/rules/ikon-open-source
```

## Pemakaian manual, tanpa agen

Baca `SKILL.md` langsung. Tiap skill berisi langkah kerja dan contoh input ke output nyata. Contoh di folder `examples/` bisa dibuka tanpa alat apa pun kecuali browser dan Python 3.

## Alat yang dipakai contoh

| Alat | Untuk | Status di VM ini |
|---|---|---|
| Python 3.12 dan Pillow 10.2.0 | Skrip `cek-aset.py` dan tes konversi gambar | Terpasang, teruji |
| ffmpeg 8.1 | Disebut di skill motion untuk ekspor video | Terpasang, tidak dipakai di repo ini |
| Node.js 24 dan npm 10.9.4 | sharp, SVGO, Motion, anime.js | Terpasang, instalasi paket belum diuji |
| sharp, SVGO, Motion, anime.js | Optimasi dan animasi di proyek nyata | Untested, lihat TESTED.md |
