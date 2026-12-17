# MCP n8n

Server MCP komunitas untuk n8n, agar agen coding bisa membaca,
membuat, dan mengelola workflow n8n lewat percakapan.

- Repo: `czlonkowski/n8n-mcp`
- Lisensi: MIT
- Commit terpin: `e3e70ba11af4` (11 Des 2026)
- Stars: 23373, push terakhir 11 Des 2026, dicek 13 Des 2026

## Pasang

Perintah di bawah ini memakai pola umum `claude mcp add`. Sesuaikan
nama server dan jalurnya dengan dokumentasi repo pada commit terpin.

```bash
claude mcp add n8n -- npx -y n8n-mcp
```

## Yang dibutuhkan

- n8n yang sedang jalan, lokal atau server sendiri.
- URL dan API key n8n, disimpan di environment variable atau di
  konfigurasi MCP agen, tidak pernah ditulis di berkas repo.

## Status

`untested` di VM ini. Tidak ada n8n yang jalan dan tidak ada API key
di VM ini. Jangan menulis kunci asli di berkas yang di-commit ke Git.
