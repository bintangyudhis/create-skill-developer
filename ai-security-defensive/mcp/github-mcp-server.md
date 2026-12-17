# GitHub MCP Server

Server MCP resmi GitHub untuk memberi agen akses ke repo, issue, pull request, dan code scanning alert lewat API GitHub.

- Repo: https://github.com/github/github-mcp-server
- Lisensi: MIT
- Commit terpin: `4a307cb0dcac` (10 Des 2026)
- Stars: 35219 pada 2026-12-12, push terakhir 11 Des 2026

## Kapan dipakai

Saat agen perlu membaca issue, membuat PR, atau memeriksa code scanning alert di repo yang kamu miliki, tanpa menulis skrip API sendiri.

## Pasang

Butuh Docker atau binary Go. Cara Docker:

```bash
docker run -i --rm -e GITHUB_PERSONAL_ACCESS_TOKEN=ghp_TOKEN_KAMU ghcr.io/github/github-mcp-server
```

Ganti `ghp_TOKEN_KAMU` dengan token GitHub milikmu. Token hanya butuh scope yang sesuai tugas, misalnya `repo` untuk repo privat dan `security_events` untuk membaca code scanning alert.

## Tambah ke Claude Code

```bash
claude mcp add github -- docker run -i --rm -e GITHUB_PERSONAL_ACCESS_TOKEN=ghp_TOKEN_KAMU ghcr.io/github/github-mcp-server
```

Perintah di atas masih `untested` di VM ini, lihat `TESTED.md`.

## Batas

- Server ini memberi agen akses tulis ke GitHub. Beri token dengan scope seminimal mungkin dan revoke bila tidak dipakai lagi.
- Jangan masukkan token ke file konfigurasi yang ter-commit.
- Token yang dipakai repo ini hanya punya scope `repo`, tanpa scope `workflow`. Jangan minta server ini membuat atau mengubah workflow GitHub Actions.
