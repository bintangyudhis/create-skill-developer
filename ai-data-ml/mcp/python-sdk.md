# MCP Python SDK

Sumber: `modelcontextprotocol/python-sdk` (MIT, 25135 stars, push 12 Des 2026, commit `51a5962b1e24`). Detail skor ada di `CURATION.md`.

## Apa yang dilakukan

SDK resmi Python untuk membangun MCP server dan client sendiri. Dipakai bila tool yang dibutuhkan tidak ada di MCP yang sudah jadi, contohnya server MCP yang membungkus pipeline data internal atau model yang hanya ada di mesin sendiri.

## Pasang

SDK ini adalah pustaka, bukan server siap pakai. Pasang dengan pip di virtualenv proyekmu:

```bash
pip install mcp
```

Lalu ikuti contoh server di repo sumber. Perintah `claude mcp add` untuk server buatan sendiri masih untested di VM ini, lihat `TESTED.md`.

## Batas

- Server MCP buatan sendiri harus ditulis dengan hati-hati: batasi tool hanya pada yang dibutuhkan, validasi semua masukan, dan jangan memberi akses tulis ke data tanpa izin.
- Jangan membungkus kredensial atau token di dalam server MCP. Pakai environment variable.
