# MCP Chrome DevTools

MCP server resmi dari tim Chrome DevTools. Dipakai untuk debug performa, periksa network, dan baca console langsung dari Chrome.

## Sumber terverifikasi

- Repo: https://github.com/ChromeDevTools/chrome-devtools-mcp
- Lisensi: Apache-2.0
- Stars: 63472 (dicek 2026-12-12)
- Commit terpin: `09ccf1c00bcb`
- Update terakhir: 2026-12-11

## Pasang

Claude Code:

```bash
claude mcp add chrome-devtools npx chrome-devtools-mcp@latest
```

Cursor, tambah ke `.cursor/mcp.json`:

```json
{
  "mcpServers": {
    "chrome-devtools": {
      "command": "npx",
      "args": ["-y", "chrome-devtools-mcp@latest"]
    }
  }
}
```

## Perintah yang bisa dipakai agen

- Baca pesan error console dan network yang gagal
- Ukur waktu muat dan cari sumber yang lambat
- Periksa request API yang dikirim halaman
- Ambil tangkapan layar elemen tertentu

## Kapan pakai ini, kapan pakai Playwright

- Chrome DevTools MCP: debug dan ukur halaman yang sudah jalan.
- Playwright MCP: otomatisasi alur pengguna dan tes end-to-end.
