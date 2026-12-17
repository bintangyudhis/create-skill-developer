# MCP FFmpeg video-creator

Server MCP FFmpeg dari video-creator/ffmpeg-mcp. Terverifikasi di CURATION.md.

## Yang disediakan

- Server MCP yang menjalankan perintah FFmpeg lewat percakapan.
- Repo: https://github.com/video-creator/ffmpeg-mcp
- Lisensi: MIT
- Commit terpin: `c2a9ab70fc82` (20 Mei 2026)
- Stars saat dicek: 159

## Cara pasang

Ikuti README repo aslinya. Perintah `claude mcp add` untuk server ini masih untested di VM ini karena `claude` tidak terpasang di sini.

## Kapan dipakai

Bila agenmu perlu memanggil FFmpeg lewat percakapan MCP dan tidak butuh guardrail KinoCut atau 41 tool ffmpeg-skill. Server ini paling sederhana dari tiga MCP di repo ini.

## Catatan

Repo ini kecil, 159 stars saat dicek, dan push terakhir 20 Mei 2026, masih di bawah 12 bulan saat dicek 13 Des 2026. Fungsinya sempit, hanya membungkus perintah FFmpeg, jadi permukaannya mudah diperiksa. Jangan beri server ini akses tulis ke folder yang berisi berkas sumber asli.
