# MCP FFmpeg Skill

Server MCP dan skill FFmpeg dari kajisho5/ffmpeg-skill. Terverifikasi di CURATION.md.

## Yang disediakan

- 41 tool FFmpeg dengan kontrak yang bisa dibaca mesin, untuk agen coding lokal.
- Server MCP plus plugin untuk Claude Code, Cursor, dan Codex.
- Repo: https://github.com/kajisho5/ffmpeg-skill
- Lisensi: MIT
- Commit terpin: `041d3f3a8ef9` (12 Des 2026)
- Stars saat dicek: 16178

## Cara pasang

Ikuti README repo aslinya. Perintah `claude mcp add` untuk server ini masih untested di VM ini karena `claude` tidak terpasang di sini.

## Kapan dipakai

Bila agenmu perlu memanggil FFmpeg lewat MCP, bukan lewat perintah shell langsung. Untuk alur clipper di repo ini, skill berkas di `skills/` sudah cukup. MCP ini adalah jalan alternatif untuk agen yang bekerja lewat tool MCP.

## Catatan

Repo ini adalah skill plus MCP, bukan alat potong otomatis. Ia menyediakan tool FFmpeg, tapi keputusan momen, hook, dan judul tetap mengikuti skill di repo ini.
