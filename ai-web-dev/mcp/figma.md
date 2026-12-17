# MCP Figma

MCP server komunitas untuk membaca desain Figma dan mengubahnya jadi kode. Dipakai di skill design-to-code saat desain sudah ada di Figma.

## Sumber terverifikasi

- Repo: https://github.com/GLips/Figma-Context-MCP
- Lisensi: MIT
- Stars: 16435 (dicek 2026-12-12)
- Commit terpin: `c083d65c7e00`
- Update terakhir: 2026-12-08

## Pasang

Butuh Figma Personal Access Token. Buat di Figma, Settings, Security, Personal access tokens. Token hanya dipakai lokal, jangan dimasukkan ke repo.

Claude Code:

```bash
claude mcp add figma-context npx -y figma-developer-mcp --stdio --figma-api-key=FIGMA_TOKEN
```

Ganti `FIGMA_TOKEN` dengan tokenmu. Lebih aman: simpan token di variabel lingkungan dan jangan tulis di perintah yang terekam.

## Perintah yang bisa dipakai agen

- Baca struktur frame dan komponen dari tautan Figma
- Ambil warna, tipografi, dan jarak dari desain
- Hasilkan kode komponen dari frame yang dipilih

## Batas

- Server ini komunitas, bukan resmi Figma. Periksa hasil kode terhadap desain sebelum dipakai.
- Token Figma memberi akses baca ke file yang bisa dibuka akunmu. Jangan pakai token dengan akses tulis bila hanya butuh baca.
