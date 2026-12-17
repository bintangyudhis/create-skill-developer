# Kurasi Sumber

Semua sumber dicek langsung lewat API GitHub pada 2026-12-12. Syarat lolos: repo ada, URL valid, tidak archived, ada lisensi, update terakhir kurang dari 12 bulan.

## Tabel skor MCP

| Sumber | Stars | Lisensi | Aktivitas commit | Commit terpin | Dokumentasi dan issue | Hasil baca kode |
|---|---|---|---|---|---|---|
| microsoft/playwright-mcp | 40947 | Apache-2.0 | 5 commit terakhir 9-11 Des 2026 | `0b105c561e98` | README, CONTRIBUTING, SECURITY lengkap | Struktur rapi, ada Dockerfile dan CI. Tidak ada kode mencurigakan pada daftar file dan README. |
| ChromeDevTools/chrome-devtools-mcp | 63472 | Apache-2.0 | 5 commit terakhir 10-11 Des 2026 | `09ccf1c00bcb` | README dan plugin untuk banyak agen | Repo resmi tim Chrome. Struktur rapi. Tidak ada kode mencurigakan pada daftar file. |
| upstash/context7 | 66297 | MIT | 5 commit terakhir 10-11 Des 2026 | `bd79dd99ee92` (master) | README, docs, SECURITY lengkap | Struktur rapi. Tidak ada kode mencurigakan pada daftar file dan README. |
| GLips/Figma-Context-MCP | 16435 | MIT | 5 commit terakhir di branch utama Juni 2026, push terakhir 8 Des 2026 | `c083d65c7e00` | README, CHANGELOG, ROADMAP, SECURITY lengkap | Server komunitas, bukan resmi Figma. Struktur rapi. Tidak ada kode mencurigakan pada daftar file. |
| browser-use/browser-use | 123301 | MIT | 5 commit terakhir 9-12 Des 2026 | `b9e14693e63f` | README, MIGRATING, CLOUD lengkap | Pustaka Python besar. Tidak ada kode mencurigakan pada daftar file dan README. |

## Skill lokal Yudhis yang diadaptasi

Skill berikut dari `~/workspace/custom-skills/` dibaca lalu ditulis ulang dengan ringkas. Bukan salinan mentah.

| Skill lokal | Dipakai di |
|---|---|
| ui-ux-pro-max, design, design-system, ui-styling, brand, banner-design, slides | `skills/ui-ux-quality` |
| frontend-design, web-design-guidelines, react-best-practices, impeccable | `skills/ui-ux-quality`, `skills/design-to-code` |
| antislop, antislop-ui, hallmark, kill-ai-slop | `skills/anti-slop-frontend` |

Atribusi: dikurasi Yudhis (bintangyudhis).

## Sumber yang dibuang

| Sumber | Alasan |
|---|---|
| `vercel/mcp` | Repo tidak ada, API GitHub mengembalikan 404 pada 2026-12-12. Deploy MCP tidak dimasukkan. Deploy ditangani skill `test-deploy` lewat Vercel CLI. |
| `supabase-community/supabase-mcp` | Repo tidak ada, API GitHub mengembalikan 404 pada 2026-12-12. Tidak dipakai. |
| `modelcontextprotocol/servers` | Repo ada dan aktif, tapi lisensi tercatat NOASSERTION di API GitHub. Tidak dipakai sebagai sumber utama. Dipakai hanya sebagai rujukan daftar server bila perlu. |
| `anthropics/claude-code` | Repo ada dan aktif (159062 stars), tapi lisensi tidak tercantum di API GitHub. Dipakai hanya sebagai rujukan instalasi Claude Code, bukan sebagai sumber kode. |

## Batas kurasi

Baca kode dilakukan pada struktur repo, README, dan metadata lewat API GitHub. Bukan audit baris per baris seluruh codebase. Repo besar seperti browser-use dan playwright-mcp tidak mungkin diaudit penuh di sini. Bila memakai sumber ini untuk produksi, jalankan audit keamanan sendiri sebelum memberi akses ke data sensitif.
