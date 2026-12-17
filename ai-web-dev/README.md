# ai-web-dev

Setup AI, skill UI/UX dan frontend, MCP, dan alur PRD ke deploy untuk proyek web.

Dikurasi Yudhis (bintangyudhis). Semua skill di sini diadaptasi dari skill lokal Yudhis dan sumber open source terverifikasi. Lihat `CURATION.md` untuk skor dan bukti tiap sumber.

## Mulai dalam 5 menit

1. Pasang Claude Code atau Cursor. Lihat `skills/setup-ai-web/SKILL.md`.
2. Salin satu skill ke folder skill agenmu. Contoh Claude Code:

```bash
mkdir -p ~/.claude/skills
cp -r skills/ui-ux-quality ~/.claude/skills/
cp -r skills/anti-slop-frontend ~/.claude/skills/
```

3. Buka proyek webmu, lalu panggil skillnya. Contoh perintah:

```text
Pakai skill ui-ux-quality untuk merancang ulang halaman beranda ini.
```

4. Untuk proyek baru, mulai dari `templates/prd.md`, isi, lalu ikuti `skills/prd-to-design/SKILL.md`.

## Isi repo

| Folder | Isi |
|---|---|
| `skills/setup-ai-web` | Pasang skill ke Claude Code dan Cursor, struktur folder, perintah awal |
| `skills/ui-ux-quality` | Desain UI/UX yang tidak generik: palet, tipografi, layout, komponen |
| `skills/anti-slop-frontend` | Deteksi dan hapus ciri khas hasil AI generik di UI dan teks |
| `skills/prd-to-design` | PRD ke wireframe ke desain |
| `skills/design-to-code` | Desain ke kode React dan Tailwind yang rapi |
| `skills/test-deploy` | Tes, checklist rilis, dan deploy ke Vercel |
| `mcp/` | Konfigurasi MCP terverifikasi: Playwright, Chrome DevTools, Figma, Context7, browser-use |
| `templates/prd.md` | Template PRD proyek web |
| `templates/checklist.md` | Checklist performa, SEO, dan aksesibilitas |
| `CURATION.md` | Tabel skor tiap sumber: stars, lisensi, aktivitas, hasil baca kode |
| `TESTED.md` | Hasil tes setup yang benar-benar dijalankan |

## Aturan tulisan repo ini

Tanpa em dash, tanpa en dash, semicolon seminimal mungkin, tanpa emoji, bahasa lugas. Dokumen utama Bahasa Indonesia. SKILL.md boleh campur istilah Inggris yang lazim.

## Lisensi dan atribusi

Karya sendiri di repo ini memakai lisensi MIT, lihat `LICENSE`. Skill lokal Yudhis diadaptasi, bukan disalin mentah. Sumber luar memakai lisensi dan atribusi aslinya, lihat `CURATION.md`.
