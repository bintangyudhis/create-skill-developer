# MCP KinoCut

Server MCP edit video dari KyaniteLabs/kinocut. Terverifikasi di CURATION.md.

## Yang disediakan

- Server MCP edit video dengan guardrail untuk agen AI, berbasis FFmpeg.
- Tool repurposing video, termasuk alur video panjang jadi klip pendek.
- Klien Python dan aturan Hyperframes.
- Repo: https://github.com/KyaniteLabs/kinocut
- Lisensi: Apache-2.0
- Commit terpin: `0f3ed26736f7` (12 Des 2026)
- Stars saat dicek: 307

## Cara pasang

Ikuti README repo aslinya. Perintah `claude mcp add` untuk server ini masih untested di VM ini karena `claude` tidak terpasang di sini.

## Kapan dipakai

Bila agenmu perlu server MCP khusus edit video dengan guardrail, misalnya membatasi operasi yang merusak berkas sumber. Untuk alur clipper di repo ini, skill berkas di `skills/` sudah cukup.

## Catatan

Repo ini masih kecil, 307 stars saat dicek, tapi aktif dan lisensinya jelas. Baca `ARCHITECTURE.md` di repo aslinya sebelum memberi akses ke berkas video penting.
