# Hasil Tes

Tanggal tes: 2026-12-12. Semua tes di bawah benar-benar dijalankan di VM ini.

## Yang dites dan lolos

| Tes | Cara | Hasil |
|---|---|---|
| Frontmatter 6 SKILL.md | Parse YAML dengan Python, periksa field `name` dan `description` | Lolos. Semua punya name dan description yang jelas. |
| Aturan tulisan | grep em dash, en dash, emoji, semicolon di semua file md | Lolos. Em dash 0, en dash 0, emoji 0, semicolon 0. |
| Tautan internal | Periksa file yang dirujuk di README dan skill | Lolos. Semua file yang dirujuk ada. |
| Secret di commit | grep pola token dan API key di semua file | Lolos. Tidak ada secret. |
| Simulasi instalasi skill | Salin 3 skill ke folder tes yang meniru `~/.claude/skills/`, periksa struktur | Lolos. Folder dan SKILL.md terbaca. |
| Paket MCP di npm | `npm view` untuk `@playwright/mcp`, `@upstash/context7-mcp`, `chrome-devtools-mcp` | Lolos. Versi terbaru: 0.0.87, 4.9.9, 1.16.0. |
| Repo sumber MCP | API GitHub untuk 5 repo, periksa ada, lisensi, archived, push terakhir | Lolos. Lihat CURATION.md. |

## Yang untested

| Item | Alasan |
|---|---|
| Perintah `claude mcp add` untuk tiap MCP | Claude Code CLI tidak terpasang di VM ini. Perintah ditulis dari dokumentasi resmi tiap repo, bukan dari hasil jalan. |
| Perintah Cursor `.cursor/mcp.json` | Cursor tidak terpasang di VM ini. Konfigurasi ditulis dari dokumentasi resmi. |
| Contoh alur penuh PRD ke desain ke kode ke deploy | Butuh proyek web nyata dan browser. Contoh di tiap SKILL.md adalah contoh tertulis, bukan hasil eksekusi end-to-end. |
| Deploy ke Vercel lewat `vercel --prod` | Tidak ada proyek contoh yang di-deploy dari repo ini. Langkah ditulis dari dokumentasi Vercel CLI. |
| MCP Figma dengan token nyata | Butuh akun dan token Figma Yudhis. Tidak dites agar tidak memakai kredensial. |
| MCP browser-use | Butuh kunci API model. Tidak dites agar tidak memakai kredensial. |

## Cara mengulang tes

```bash
cd ai-web-dev
python3 -c "import glob
for f in sorted(glob.glob('skills/*/SKILL.md')):
    print(f)"
python3 -c "import glob
total = 0
for f in glob.glob('**/*.md', recursive=True):
    t = open(f, encoding='utf-8').read()
    total += t.count(chr(0x2014)) + t.count(chr(0x2013))
print(total)"
npm view @playwright/mcp version
```
