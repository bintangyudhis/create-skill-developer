# MCP Postgres

Sumber: `crystaldba/postgres-mcp` (MIT, 3533 stars, push 30 Nov 2026, commit `03c9b31684c1`). Detail skor ada di `CURATION.md`.

## Apa yang dilakukan

MCP server ini memberi agen akses baca ke database Postgres: daftar tabel, baca skema, dan menjalankan query SELECT. Dipakai untuk ingest data dari database ke analisis atau pipeline ML tanpa menulis kredensial di chat.

## Pasang

Perintah `claude mcp add` untuk MCP ini masih untested di VM ini, lihat `TESTED.md`. Ikuti README di repo sumber untuk perintah pastinya. Pasang hanya ke database milik sendiri atau database yang pemiliknya memberi izin baca.

## Batas

- Beri akses baca saja. Jangan memberi kredensial dengan hak tulis atau hapus ke MCP.
- Jangan menjalankan query pada database produksi di jam sibuk tanpa izin. Query berat bisa memperlambat layanan.
- Hasil query bisa berisi data pribadi. Jangan menyalin hasil query ke chat publik atau repo.
