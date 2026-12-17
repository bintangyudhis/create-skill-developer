# MCP context7

Server MCP dari `upstash/context7`. Lisensi MIT. Repo terverifikasi: 66.297 stars, push terakhir 2026-12-12, tidak archived.

Sumber: https://github.com/upstash/context7

## Fungsi

Agen AI mengambil dokumentasi library terbaru dari sumber resmi, bukan dari ingatan model. Penting untuk mobile karena API Android, Flutter, dan React Native berubah cepat. Tanpa ini agen sering menulis API yang sudah kedaluwarsa.

## Pasang

Paket npm `@upstash/context7-mcp`, versi 4.9.9 saat dicek 2026-12-12.

Claude Code:

```bash
claude mcp add context7 -- npx -y @upstash/context7-mcp
```

Konfigurasi manual:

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

Saat bertanya soal library, sebut nama library dan minta agen memakai Context7:

```text
Pakai Context7 untuk dokumentasi Room terbaru, lalu buatkan
NoteDao dengan query hapus catatan yang diarsipkan.
```

## Batas

- Dokumentasi yang diambil hanya sebagus sumbernya. Library tanpa dokumentasi resmi tidak terbantu.
- Butuh akses internet ke layanan Context7.
- Perintah `claude mcp add` belum dijalankan di VM ini karena Claude Code CLI tidak terpasang. Lihat `TESTED.md`.
