# MCP Context7 (Dokumentasi Library)

MCP server untuk mengambil dokumentasi library terbaru. Dipakai saat agen menulis kode dengan library yang versinya berubah cepat, supaya tidak mengarang API yang sudah tidak ada.

## Sumber terverifikasi

- Repo: https://github.com/upstash/context7
- Lisensi: MIT
- Stars: 66297 (dicek 2026-12-12)
- Commit terpin: `bd79dd99ee92` (branch master)
- Update terakhir: 2026-12-11

## Pasang

Claude Code:

```bash
claude mcp add context7 npx -y @upstash/context7-mcp
```

Cursor, tambah ke `.cursor/mcp.json`:

```json
{
  "mcpServers": {
    "context7": {
      "command": "npx",
      "args": ["-y", "@upstash/context7-mcp"]
    }
  }
}
```

## Cara pakai

- Sebelum menulis kode dengan library baru, minta agen menyelesaikan nama library lewat Context7, lalu mengambil dokumentasinya.
- Contoh perintah:

```text
Pakai Context7 untuk mengambil dokumentasi terbaru Next.js App Router,
lalu buat halaman sesuai dokumentasi itu.
```

## Batas

- Dokumentasi yang diambil sebagus sumbernya. Bila library tidak ada di Context7, baca dokumentasi resmi langsung dari situsnya.
