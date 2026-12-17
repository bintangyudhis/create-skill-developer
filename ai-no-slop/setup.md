# Setup

Cara memasang skill dari repo ini ke agen coding yang kamu pakai.

## Claude Code

Salin folder skill yang kamu butuhkan ke `~/.claude/skills/`:

```bash
mkdir -p ~/.claude/skills
cp -r skills/tulis-anti-slop ~/.claude/skills/
cp -r skills/desain-anti-slop ~/.claude/skills/
cp -r skills/kode-anti-slop ~/.claude/skills/
cp -r skills/riset-anti-slop ~/.claude/skills/
cp -r skills/laporan-anti-slop ~/.claude/skills/
cp -r skills/prompt-gambar-anti-slop ~/.claude/skills/
```

Mulai sesi baru supaya skill terbaca. Panggil skill dengan namanya saat tugasnya cocok, contohnya: "pakai skill tulis-anti-slop untuk teks ini".

## Cursor

Salin isi tiap `SKILL.md` ke `.cursor/rules/` di proyekmu, satu berkas per skill. Contoh:

```bash
mkdir -p .cursor/rules
cp skills/tulis-anti-slop/SKILL.md .cursor/rules/tulis-anti-slop.md
cp skills/kode-anti-slop/SKILL.md .cursor/rules/kode-anti-slop.md
```

## Agen lain

Skill ini berkas Markdown biasa dengan frontmatter `name` dan `description`. Agen apa pun yang membaca berkas instruksi bisa memakai `SKILL.md` secara langsung. Letakkan folder skill di tempat agenmu membaca instruksi, lalu rujuk namanya di instruksi proyekmu.

## Checklist review

Salin `templates/review-checklist.md` ke proyekmu dan jalankan sebelum mengirim output AI apa pun. Tiga contoh review nyata ada di `examples/`.

## Skrip pemeriksa tulisan

Skrip `examples/scripts/check-tulisan.py` butuh Python 3 saja, tanpa dependensi tambahan. Jalankan pada berkas teks apa pun:

```bash
python3 examples/scripts/check-tulisan.py berkas.txt
```

Keluar dengan kode 0 bila tidak ada temuan, kode 1 bila ada temuan. Skrip ini memeriksa kata, bukan struktur. Review manual dengan checklist tetap harus jalan.
