# Kurasi Sumber

Semua sumber dicek langsung lewat API GitHub pada 13 Des 2026, memakai
token dari credential store VM. Kriteria lolos: repo ada, tidak
archived, lisensi jelas, dan push terakhir kurang dari 12 bulan. Angka
stars dan push diambil dari respons API pada tanggal itu.

Batas pemeriksaan kode: yang diperiksa adalah metadata API, deskripsi,
lisensi, dan aktivitas commit tiap repo, bukan audit baris demi baris
seluruh codebase. Repo sebesar Firecrawl dan MarkItDown tidak mungkin
diaudit penuh di satu sesi. Tidak ada kode mencurigakan yang ditemukan
pada metadata dan deskripsi yang diperiksa. Bila kamu memakai tool dari
repo ini di produksi, jalankan pemindai keamananmu sendiri sebelum
deploy.

## Tujuh repo dengan lisensi yang dikonfirmasi dari berkas

API GitHub melaporkan lisensi NOASSERTION atau tanpa lisensi untuk
tujuh repo di bawah ini, tetapi lisensi masing-masing terbukti dari
berkas di dalam repo, dicek langsung lewat API contents pada 13 Des
2026:

- `quarto-dev/quarto-cli`: `COPYING.md` berisi teks MIT License,
  copyright Posit Software, PBC. Dipakai sebagai MIT.
- `sphinx-doc/sphinx`: `LICENSE.rst` menyatakan semua kode Sphinx
  berlisensi BSD 2-Clause. Dipakai sebagai BSD-2-Clause.
- `zotero/zotero`: `COPYING` berisi teks GNU Affero General Public
  License. Dipakai sebagai AGPL-3.0.
- `citation-style-language/styles`: README memuat badge dan tautan
  lisensi CC BY-SA 3.0. Dipakai sebagai CC BY-SA 3.0.
- `vercel-labs/agent-skills`: bagian License di README menyatakan
  MIT. Dipakai sebagai MIT.
- `anthropics/skills`: README menyatakan skill berlisensi Apache 2.0.
  Dipakai sebagai Apache-2.0.
- `openai/skills`: README menyatakan lisensi tiap skill ada di
  `LICENSE.txt` di folder skill itu. Berkas
  `skills/.curated/aspnet-core/LICENSE.txt` dicek dan berisi teks
  Apache License 2.0. Dipakai sebagai Apache-2.0 per skill.

## Catatan lisensi AGPL dan GPL

Firecrawl dan Zotero berlisensi AGPL-3.0, Pandoc berlisensi GPL-2.0.
Repo ini hanya menautkan ketiganya dan menulis contoh sendiri dari
dokumentasinya, tanpa menyalin kode ketiganya, jadi tidak ada kewajiban
lisensi yang menular ke repo ini. Bila kamu memodifikasi salah satunya
dan menjalankannya sebagai layanan jaringan, baca kewajiban lisensinya
dulu. D2 berlisensi MPL-2.0 dan dipakai dengan cara yang sama, hanya
ditautkan tanpa salin kode.

## API pustaka sebagai sumber, bukan repo

Skill riset-web memakai tiga API pustaka publik yang bukan repo GitHub:
Crossref, OpenAlex, dan Semantic Scholar. Ketiganya tidak masuk tabel
skor karena tidak ada repo untuk dinilai. Crossref teruji jalan tanpa
kunci di VM ini. OpenAlex dan Semantic Scholar mengembalikan 429 pada
13 Des 2026 karena jatah harian IP bersama sudah habis, jadi keduanya
membutuhkan kunci gratis sendiri untuk dipakai. Detailnya ada di
`TESTED.md`.

## Dibuang

| Calon sumber | Alasan |
|---|---|
| `mkdocs/mkdocs` | Push terakhir 20 Okt 2025, lebih dari 12 bulan sebelum 13 Des 2026. Tidak memenuhi kriteria aktivitas. |
| `ourresearch/openalex` | Push terakhir 13 Jan 2024, sudah basi. API OpenAlex tetap disebut di skill riset-web sebagai API publik, bukan sebagai repo. |
| `Crossref/rest-api-doc` | Push terakhir 25 Sep 2024 dan lisensi NOASSERTION. API Crossref tetap disebut di skill riset-web sebagai API publik dan teruji jalan. |
| `allenai/s2orc` | Push terakhir 26 Apr 2024, sudah basi. |
| `koaning/arxiv-frontpage` | Tanpa lisensi dan hanya 112 stars. Tidak memenuhi kriteria lisensi jelas. |

## Tabel skor

Skor 1 sampai 5 per kolom. Kolom: bintang dan aktivitas, lisensi,
bukti nyata, dokumentasi dan issue, hasil baca metadata.

| Sumber | Bintang dan aktivitas | Lisensi | Bukti nyata | Dokumentasi dan issue | Baca metadata | Skor total |
|---|---|---|---|---|---|---|
| `assafelovic/gpt-researcher` | 5 (31151 stars, push 28 Nov 2026) | 5 (Apache-2.0) | 5 (agen riset mendalam) | 5 | 5 | 25 |
| `tavily-ai/tavily-mcp` | 4 (2518 stars, push 12 Des 2026) | 5 (MIT) | 5 (MCP pencarian siap produksi) | 5 | 5 | 24 |
| `exa-labs/exa-mcp-server` | 4 (5329 stars, push 2 Des 2026) | 5 (MIT) | 5 (MCP pencarian dan crawl) | 5 | 5 | 24 |
| `mendableai/firecrawl` | 5 (219717 stars, push 12 Des 2026) | 4 (AGPL-3.0, lihat catatan di atas) | 5 (infrastruktur pengetahuan agen) | 5 | 5 | 24 |
| `microsoft/markitdown` | 5 (201196 stars, push 3 Des 2026) | 5 (MIT) | 5 (konversi dokumen ke Markdown) | 5 | 5 | 25 |
| `DS4SD/docling` | 5 (71881 stars, push 12 Des 2026) | 5 (MIT) | 5 (dokumen siap untuk gen AI) | 5 | 5 | 25 |
| `Unstructured-IO/unstructured` | 5 (15850 stars, push 12 Des 2026) | 5 (Apache-2.0) | 5 (dokumen ke data terstruktur) | 5 | 5 | 25 |
| `typst/typst` | 5 (57879 stars, push 12 Des 2026) | 5 (Apache-2.0) | 5 (typesetting modern) | 5 | 5 | 25 |
| `mermaid-js/mermaid` | 5 (91426 stars, push 12 Des 2026) | 5 (MIT) | 5 (diagram dari teks) | 5 | 5 | 25 |
| `terrastruct/d2` | 5 (26123 stars, push 12 Des 2026) | 5 (MPL-2.0) | 5 (diagram dari teks) | 5 | 5 | 25 |
| `quarto-dev/quarto-cli` | 4 (6267 stars, push 11 Des 2026) | 5 (MIT, konfirmasi berkas) | 5 (publikasi ilmiah) | 5 | 5 | 24 |
| `sphinx-doc/sphinx` | 4 (8121 stars, push 7 Des 2026) | 5 (BSD-2-Clause, konfirmasi berkas) | 5 (generator dokumentasi) | 5 | 5 | 24 |
| `zotero/zotero` | 5 (16182 stars, push 12 Des 2026) | 4 (AGPL-3.0, lihat catatan di atas) | 5 (pengelola referensi) | 5 | 5 | 24 |
| `citation-style-language/styles` | 4 (3949 stars, push 11 Des 2026) | 5 (CC BY-SA 3.0, konfirmasi README) | 5 (lebih dari 12000 gaya sitasi) | 5 | 5 | 24 |
| `jgm/pandoc` | 5 (47340 stars, push 12 Des 2026) | 4 (GPL-2.0, lihat catatan di atas) | 5 (konverter markup universal) | 5 | 5 | 24 |
| `retorquere/zotero-better-bibtex` | 4 (7366 stars, push 12 Des 2026) | 5 (MIT) | 5 (BibTeX stabil untuk Zotero) | 5 | 5 | 24 |
| `google-research/arxiv-latex-cleaner` | 4 (7189 stars, push 30 Nov 2026) | 5 (Apache-2.0) | 5 (pembersih LaTeX arXiv) | 5 | 5 | 24 |
| `vercel-labs/agent-skills` | 5 (35848 stars, push 11 Des 2026) | 5 (MIT, konfirmasi README) | 5 (kumpulan skill agen resmi Vercel) | 5 | 5 | 25 |
| `openai/skills` | 5 (29477 stars, push 28 Okt 2026) | 5 (Apache-2.0 per skill, konfirmasi berkas) | 5 (katalog skill Codex, ada skill pdf) | 5 | 5 | 25 |
| `anthropics/skills` | 5 (207363 stars, push 4 Des 2026) | 5 (Apache-2.0, konfirmasi README) | 5 (skill dokumen resmi Anthropic) | 5 | 5 | 25 |

## Commit terpin

Commit HEAD branch default pada 13 Des 2026, diambil lewat API GitHub:

| Repo | Commit | Tanggal |
|---|---|---|
| `assafelovic/gpt-researcher` | `38bfe6814ef4` | 28 Nov 2026 |
| `tavily-ai/tavily-mcp` | `a65282ee41f1` | 18 Nov 2026 |
| `exa-labs/exa-mcp-server` | `54b04a646d08` | 2 Des 2026 |
| `mendableai/firecrawl` | `97f726cb4723` | 11 Des 2026 |
| `microsoft/markitdown` | `06dd724d5ea9` | 3 Des 2026 |
| `DS4SD/docling` | `8020a63ab69d` | 12 Des 2026 |
| `Unstructured-IO/unstructured` | `375c32e34583` | 12 Des 2026 |
| `typst/typst` | `1af45c6794f4` | 11 Des 2026 |
| `mermaid-js/mermaid` | `37aed1afb1cb` | 12 Des 2026 |
| `terrastruct/d2` | `bd6dd02fa15b` | 12 Des 2026 |
| `quarto-dev/quarto-cli` | `3884a5a2af5e` | 11 Des 2026 |
| `sphinx-doc/sphinx` | `456bf308c6fd` | 4 Des 2026 |
| `zotero/zotero` | `8404ffd67e66` | 12 Des 2026 |
| `citation-style-language/styles` | `3e7cf0b65baf` | 11 Des 2026 |
| `jgm/pandoc` | `a446671e98e7` | 12 Des 2026 |
| `retorquere/zotero-better-bibtex` | `0c578ffca7f4` | 12 Des 2026 |
| `google-research/arxiv-latex-cleaner` | `82d0a00a6e38` | 30 Nov 2026 |
| `vercel-labs/agent-skills` | `18e8440f8e9e` | 11 Des 2026 |
| `openai/skills` | `49f948faa925` | 24 Jun 2026 |
| `anthropics/skills` | `c82f95bc9d46` | 4 Des 2026 |

Catatan: commit HEAD `openai/skills` bertanggal 24 Jun 2026, tetapi
push terakhir repo itu 28 Okt 2026. Push terakhir itu berasal dari
cabang atau tag lain, bukan dari HEAD branch default. Repo tetap lolos
karena push terakhirnya kurang dari 12 bulan. Hal yang sama berlaku
untuk `tavily-ai/tavily-mcp`: HEAD 18 Nov 2026, push terakhir 12 Des
2026.
