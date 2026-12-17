# Cara Pasang

## Skill berkas

Skill di repo ini adalah folder berisi `SKILL.md`. Salin folder skill ke folder skill agenmu.

Claude Code:

```bash
mkdir -p ~/.claude/skills
cp -r skills/screenshot-to-code ~/.claude/skills/
cp -r skills/url-to-code ~/.claude/skills/
cp -r skills/design-token-extraction ~/.claude/skills/
cp -r skills/mcp-browser-inspection ~/.claude/skills/
cp -r skills/visual-verification ~/.claude/skills/
cp -r skills/clone-report ~/.claude/skills/
```

Cursor: salin folder skill ke `.cursor/rules/` di proyekmu. Periksa nama skill tidak bentrok dengan aturan yang sudah ada.

## Tool yang dibutuhkan

| Tool | Untuk | Status di VM ini |
|---|---|---|
| Python 3.12 | Skrip `extract-tokens.py` dan `compare-images.py` | Terpasang, teruji jalan |
| Pillow 10.2 | Skrip `compare-images.py` | Terpasang, teruji jalan |
| FFmpeg 8.1 | Ekstrak frame dan ukur PSNR | Terpasang, teruji jalan |
| Node 24 | pixelmatch dan MCP lewat npx | Terpasang, pixelmatch teruji jalan |
| Playwright MCP 0.0.87 | Inspeksi browser lewat MCP | `--version` teruji jalan, inspeksi nyata untested |
| Chrome DevTools MCP 1.16.0 | Inspeksi browser lewat MCP | `--version` teruji jalan, inspeksi nyata untested |
| screenshot-to-code | Screenshot jadi kode | Butuh kunci API model, untested |

## MCP

Salin konfigurasi dari `mcp/playwright-mcp.md` atau `mcp/chrome-devtools-mcp.md` ke konfigurasi MCP agenmu. Jangan tulis kunci API di berkas konfigurasi yang di-commit. Kunci disimpan di variabel lingkungan.

## Contoh latihan

Situs latihan ada di `examples/practice-site/`. Buka `index.html` di browser dan jalankan skrip contoh dari `examples/`. Semua angka hasil tes ada di `TESTED.md`.
