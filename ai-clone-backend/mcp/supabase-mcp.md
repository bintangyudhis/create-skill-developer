# MCP Supabase

MCP server komunitas untuk mengelola proyek Supabase dan skema Postgres lewat agen AI. Dipakai untuk membaca skema, menjalankan query, dan memeriksa migrasi di proyek Supabase milik sendiri.

## Sumber terverifikasi

- Repo: https://github.com/supabase-community/supabase-mcp
- Lisensi: Apache-2.0
- Stars: 3055 (dicek 2026-12-13)
- Commit terpin: `85d9d8601d7c`
- Update terakhir: 2026-12-10

## Pasang

Claude Code, tambah lewat CLI:

```bash
claude mcp add supabase npx -y @supabase/mcp-server-supabase@latest --access-token <token>
```

Ganti `<token>` dengan personal access token Supabase milik sendiri. Jangan tulis token di berkas yang di-commit. Token disimpan di variabel lingkungan.

## Perintah yang bisa dipakai agen

- Baca daftar tabel dan kolom di proyek milik sendiri
- Periksa hasil migrasi dan skema yang sedang jalan
- Jalankan query baca untuk memeriksa data contoh

## Contoh input ke output

Input:

```text
Tampilkan skema tabel orders di proyek Supabase saya.
```

Output yang diharapkan: daftar kolom, tipe, dan relasi tabel orders.

## Status tes di VM ini

Perintah `claude mcp add` dan koneksi ke Supabase masih untested karena tidak ada token Supabase di VM ini. Lihat `TESTED.md`. Perintah di atas memakai sintaks dari README resmi repo tersebut.

## Batas

Hanya dipakai untuk proyek Supabase milik sendiri. Jangan dipakai untuk membaca proyek orang lain. Jangan jalankan query tulis tanpa rencana migrasi yang sudah ditulis dulu.
