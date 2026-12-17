# Tavily MCP

Server MCP Tavily memberi agen kemampuan mencari web, mengekstrak isi
halaman, memetakan situs, dan merayapi halaman lewat satu server.

- Repo: `tavily-ai/tavily-mcp` (MIT, commit `a65282ee41f1`)
- Butuh kunci API Tavily, daftar di situs Tavily. Kunci gratis punya
  jatah bulanan yang terbatas.
- Perintah pemasangan ke Claude Code:

```bash
claude mcp add tavily-mcp -- npx -y tavily-mcp --api-key KUNCI_TAVILY
```

Ganti KUNCI_TAVILY dengan kunci API Tavily milikmu. Jangan menulis
kunci asli di berkas yang di-commit ke Git.

Status: `untested`. Perintah di atas belum dijalankan di VM ini karena
tidak ada kunci API Tavily. Jangan klaim sudah teruji sebelum ada yang
menjalankannya dengan kunci sendiri dan mencatat hasilnya di `TESTED.md`.
