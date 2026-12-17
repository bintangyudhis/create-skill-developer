# MCP GitHub

MCP server resmi GitHub untuk mengelola repo, issue, dan pull request lewat agen AI. Dipakai untuk membaca repo dan memeriksa status CI milik sendiri.

## Sumber terverifikasi

- Repo: https://github.com/github/github-mcp-server
- Lisensi: MIT
- Stars: 35219 (dicek 13 Des 2026)
- Commit terpin: `4a307cb0dcac677c66d1df04b346a3745bcceefb`
- Update terakhir: 11 Des 2026

## Pasang

Claude Code, tambah lewat CLI:

```bash
claude mcp add github docker run -i --rm -e GITHUB_PERSONAL_ACCESS_TOKEN ghcr.io/github/github-mcp-server
```

Ganti token dengan Personal Access Token GitHub milik sendiri, simpan di variabel lingkungan. Jangan tulis token di berkas yang di-commit.

## Perintah yang bisa dipakai agen

- Baca daftar repo, issue, dan pull request milik sendiri
- Periksa status workflow dan hasil CI
- Baca isi berkas di repo milik sendiri

## Contoh input ke output

Input:

```text
Tampilkan pull request terbuka di repo ai-devops saya.
```

Output yang diharapkan: daftar pull request terbuka dengan judul, nomor, dan status CI.

## Status tes di VM ini

Perintah `claude mcp add` dan koneksi ke GitHub masih untested karena tidak ada instalasi Claude Code di VM ini. Lihat `TESTED.md`. Perintah di atas memakai sintaks dari README resmi repo tersebut.

## Batas

Hanya dipakai untuk repo milik sendiri atau repo yang kamu punya aksesnya. Jangan dipakai untuk mengubah repo orang lain tanpa izin.
