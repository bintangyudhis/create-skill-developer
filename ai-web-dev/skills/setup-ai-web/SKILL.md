---
name: setup-ai-web
description: "Pasang skill AI untuk proyek web ke Claude Code atau Cursor, siapkan struktur folder, dan jalankan perintah awal. Pakai saat memulai proyek web baru atau saat menyiapkan agen AI di proyek web yang sudah ada."
---

# Setup AI untuk Proyek Web

## Kapan dipakai

Proyek web baru yang butuh agen AI, atau proyek lama yang belum punya skill dan aturan kerja untuk agen.

## Langkah

### 1. Pilih agen

- Claude Code: CLI resmi Anthropic, skill dibaca dari `~/.claude/skills/` atau `.claude/skills/` di repo.
- Cursor: editor berbasis VS Code, skill dan aturan dibaca dari `.cursor/rules/` dan `.cursor/skills/`.

### 2. Pasang skill dari repo ini

Claude Code:

```bash
mkdir -p ~/.claude/skills
cp -r skills/ui-ux-quality ~/.claude/skills/
cp -r skills/anti-slop-frontend ~/.claude/skills/
cp -r skills/prd-to-design ~/.claude/skills/
cp -r skills/design-to-code ~/.claude/skills/
cp -r skills/test-deploy ~/.claude/skills/
```

Cursor (aturan repo, berlaku untuk semua anggota tim):

```bash
mkdir -p .cursor/rules
cp skills/ui-ux-quality/SKILL.md .cursor/rules/ui-ux-quality.mdc
cp skills/anti-slop-frontend/SKILL.md .cursor/rules/anti-slop-frontend.mdc
```

Catatan: file `.mdc` Cursor butuh frontmatter `description` dan `globs` di atas. Tambahkan di baris pertama file salinan:

```yaml
---
description: "Aturan UI dan anti-slop untuk proyek ini"
globs: ["**/*.tsx", "**/*.css"]
---
```

### 3. Struktur folder proyek

```text
proyek-web/
  .claude/skills/        # skill khusus proyek (opsional)
  .cursor/rules/         # aturan Cursor (opsional)
  docs/prd.md            # salin dari templates/prd.md repo ini
  src/
    app/                 # halaman dan routing
    components/          # komponen UI
    lib/                 # util dan klien API
  public/
```

### 4. Perintah awal

Jalankan di root proyek sebelum menulis kode:

```text
Baca docs/prd.md. Buat daftar tugas berdasarkan PRD, urutkan dari fondasi
ke fitur. Jangan tulis kode dulu sebelum daftar tugas disetujui.
```

Lalu untuk tiap tugas:

```text
Kerjakan tugas 1 dari daftar. Ikuti skill ui-ux-quality dan
anti-slop-frontend. Setelah selesai, jalankan build dan tes.
```

### 5. Verifikasi instalasi

- Claude Code: ketik `/` di prompt, skill yang terpasang muncul di daftar.
- Cursor: buka Settings, Rules, pastikan file aturan terbaca.
- Bila skill tidak muncul, cek nama folder sama dengan `name` di frontmatter SKILL.md.

## Contoh input ke output

Input:

```text
Proyek baru: landing page toko kopi. Stack Next.js + Tailwind.
Pasang skill yang perlu dan buat struktur awal.
```

Output yang diharapkan:

- Folder `~/.claude/skills/` berisi `ui-ux-quality` dan `anti-slop-frontend`.
- Struktur folder proyek sesuai langkah 3.
- File `docs/prd.md` terisi dari template, dengan nama toko, target pengunjung, dan 3 halaman utama.
- Daftar tugas bernomor, menunggu persetujuan sebelum kode ditulis.
