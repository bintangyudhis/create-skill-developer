# MCP Jupyter

Sumber: `datalayer/jupyter-mcp-server` (BSD-3-Clause, 1340 stars, push 12 Des 2026, commit `1552a9283801`). Detail skor ada di `CURATION.md`.

## Apa yang dilakukan

MCP server ini memberi agen akses ke Jupyter: menjalankan sel, membaca notebook, dan memeriksa kernel yang jalan. Agen bisa menjalankan analisis di notebook yang sama dengan yang dibuka pengguna, tanpa menyalin kode keluar masuk chat.

## Pasang

Perintah `claude mcp add` untuk MCP ini masih untested di VM ini, lihat `TESTED.md`. Ikuti README di repo sumber untuk perintah pastinya, karena nama server dan argumen bisa berubah. Jangan pasang MCP ini ke Jupyter yang berisi data orang lain tanpa izin pemilik data.

## Batas

- MCP ini hanya berguna bila Jupyter sudah jalan di mesin yang sama dengan agen.
- Jangan menjalankan sel yang menghapus data atau menulis ke berkas produksi lewat MCP tanpa memeriksa dulu isi selnya.
