# Exa MCP

Server MCP Exa memberi agen kemampuan mencari web dan merayapi halaman
dengan hasil yang dioptimalkan untuk riset dan agen.

- Repo: `exa-labs/exa-mcp-server` (MIT, commit `54b04a646d08`)
- Butuh kunci API Exa, daftar di situs Exa. Kunci gratis punya jatah
  yang terbatas.
- Perintah pemasangan ke Claude Code:

```bash
claude mcp add exa -- npx -y exa-mcp-server --api-key KUNCI_EXA
```

Ganti KUNCI_EXA dengan kunci API Exa milikmu. Jangan menulis kunci
asli di berkas yang di-commit ke Git.

Status: `untested`. Perintah di atas belum dijalankan di VM ini karena
tidak ada kunci API Exa. Jangan klaim sudah teruji sebelum ada yang
menjalankannya dengan kunci sendiri dan mencatat hasilnya di `TESTED.md`.
