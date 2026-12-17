# MCP Chrome DevTools

MCP server resmi dari tim Chrome DevTools. Dipakai untuk debug performa, periksa network, dan baca console langsung dari Chrome.

## Sumber terverifikasi

- Repo: https://github.com/ChromeDevTools/chrome-devtools-mcp
- Lisensi: Apache-2.0
- Stars: 63477 (dicek 2026-12-13)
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

- Baca pesan error di console browser
- Periksa request network yang gagal
- Baca CSS terhitung untuk elemen kunci
- Ukur performa halaman

## Contoh input ke output

Input:

```text
Buka URL pratinjau, baca error console, dan beri tahu warna terhitung
tombol utama.
```

Output yang diharapkan: daftar error console plus nilai warna, font, dan spasi tombol utama.

## Status tes di VM ini

Perintah `npx --yes chrome-devtools-mcp@latest --version` teruji jalan dan mencetak 1.16.0. Inspeksi browser nyata untested karena Chrome di VM ini terikat kebijakan VM. Lihat `TESTED.md`.

## Batas

Hanya dipakai untuk halaman milik sendiri atau berlisensi terbuka. Jangan dipakai untuk melewati login, paywall, atau bot wall.
