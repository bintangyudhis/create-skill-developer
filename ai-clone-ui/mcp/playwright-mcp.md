# MCP Playwright

MCP server resmi untuk mengendalikan browser lewat Playwright. Dipakai untuk tes end-to-end, tangkap layar, dan periksa halaman yang sudah di-deploy.

## Sumber terverifikasi

- Repo: https://github.com/microsoft/playwright-mcp
- Lisensi: Apache-2.0
- Stars: 40947 (dicek 2026-12-13)
- Commit terpin: `0b105c561e98`
- Update terakhir: 2026-12-11

## Pasang

Claude Code, tambah lewat CLI:

```bash
claude mcp add playwright npx @playwright/mcp@latest
```

Cursor, tambah ke `.cursor/mcp.json`:

```json
{
  "mcpServers": {
    "playwright": {
      "command": "npx",
      "args": ["-y", "@playwright/mcp@latest"]
    }
  }
}
```

## Perintah yang bisa dipakai agen

- Buka URL dan periksa halaman sudah tampil benar
- Klik tombol dan isi form seperti pengguna
- Tangkap layar halaman untuk audit visual
- Baca pesan error di console browser

## Contoh input ke output

Input:

```text
Buka URL pratinjau, tangkap layar beranda di lebar 1280 dan 360 piksel,
laporkan yang rusak.
```

Output yang diharapkan: dua tangkapan layar plus daftar masalah yang ditemukan, misal tombol terpotong di lebar 360 piksel.

## Status tes di VM ini

Perintah `npx --yes @playwright/mcp@latest --version` teruji jalan dan mencetak 0.0.87. Inspeksi browser nyata untested karena tidak ada browser Playwright terpasang di VM ini. Lihat `TESTED.md`.

## Batas

Hanya dipakai untuk halaman milik sendiri atau berlisensi terbuka. Jangan dipakai untuk melewati login, paywall, atau bot wall.
