# ai-research-docs

Skill riset web, ringkasan, penulisan teknis, sitasi, dan telaah
literatur siap pakai untuk agen coding: mencari sumber yang bisa
dipercaya, meringkas tanpa mengubah makna, menulis dokumen teknis yang
strukturnya konsisten, mengutip dengan benar, dan membandingkan sumber
untuk menemukan kesenjangan. Repo ini berisi lima skill, dua catatan
MCP, dan lima contoh yang benar-benar dijalankan di VM ini.

Dikurasi Yudhis (bintangyudhis). Lihat `CURATION.md` untuk skor dan
bukti tiap sumber. Lihat `TESTED.md` untuk hasil tes yang benar-benar
dijalankan di VM ini.

## Kenapa repo ini layak dibangun

Riset dan penulisan adalah bagian yang paling mudah dikarang oleh AI:
sumber yang tidak pernah diperiksa, ringkasan yang menambah klaim,
sitasi yang tidak cocok dengan daftar pustaka, dan klaim kesenjangan
yang tidak punya bukti. Repo ini layak karena sumber utamanya lolos
verifikasi langsung lewat API GitHub pada 13 Des 2026: 20 repo
terverifikasi ada, tidak archived, lisensi jelas, dan push terakhir
kurang dari 12 bulan. Lima contoh di repo ini dijalankan sungguhan dan
angkanya tercatat di `TESTED.md`, bukan angka karangan. Yang tidak bisa
dites di VM ini diberi label `untested` beserta alasannya.

Tiga keputusan kurasi yang penting. Pertama, tujuh repo melaporkan
lisensi NOASSERTION atau tanpa lisensi di API GitHub, tetapi lisensinya
terbukti dari berkas di dalam repo: Quarto MIT dari `COPYING.md`,
Sphinx BSD 2-Clause dari `LICENSE.rst`, Zotero AGPL-3.0 dari `COPYING`,
gaya CSL CC BY-SA 3.0 dari badge di README, agent-skills Vercel MIT
dari bagian License di README, skills Anthropic Apache-2.0 dari
teks README, dan skills OpenAI Apache-2.0 per skill dari `LICENSE.txt`
di tiap folder skill. Ketujuhnya tetap dipakai dengan catatan ini. Kedua, dua
API pustaka besar tidak bisa dipakai tanpa kunci di VM ini karena jatah
IP bersama habis: OpenAlex dan Semantic Scholar mengembalikan 429.
Crossref yang tidak butuh kunci teruji jalan dan dipakai untuk contoh
pencarian. Ketiga, Firecrawl dan Zotero berlisensi AGPL-3.0 dan Pandoc
berlisensi GPL-2.0. Repo ini hanya menautkan ketiganya tanpa menyalin
kode, jadi tidak ada kewajiban lisensi yang menular ke repo ini.

## Mulai dalam 5 menit

1. Pilih skill yang kamu butuhkan. Daftar lengkap ada di bawah.
2. Salin folder skill ke folder skill agenmu. Contoh Claude Code:

```bash
mkdir -p ~/.claude/skills
cp -r skills/riset-web ~/.claude/skills/
cp -r skills/ringkasan ~/.claude/skills/
cp -r skills/penulisan-teknis ~/.claude/skills/
cp -r skills/sitasi ~/.claude/skills/
cp -r skills/telaah-literatur ~/.claude/skills/
```

Untuk Cursor, salin isi tiap `SKILL.md` ke `.cursor/rules/` di
proyekmu. Detail lengkap ada di `setup.md`.

3. Cari pustaka nyata lewat API Crossref tanpa kunci:

```bash
python3 examples/riset-web/cari-pustaka.py "large language model summarization"
```

Hasil yang benar: 5 hasil dengan judul, penulis, tahun, dan DOI.
Angka lengkap ada di `TESTED.md`.

4. Jalankan pemeriksa contoh di repo ini:

```bash
python3 examples/scripts/check-research-docs.py
```

Hasil yang benar: semua pemeriksaan lolos dan kode keluar 0.

5. Format tiga entri BibTeX ke gaya APA 7:

```bash
python3 examples/sitasi/sitasi.py examples/sitasi/referensi.bib
```

Hasil yang benar: 3 entri terformat, termasuk Vaswani dkk. (2017).

## Isi repo

| Folder | Isi |
|---|---|
| `skills/riset-web` | Pertanyaan riset, jalur pencarian per jenis sumber, empat pertanyaan kredibilitas, contoh pencarian Crossref |
| `skills/ringkasan` | Teks bersih dulu, baca seluruh dokumen, ekstraktif lawan abstraktif, contoh perangkum yang dijalankan |
| `skills/penulisan-teknis` | Kerangka, penomoran bab tabel gambar, diagram sebagai teks, contoh pemeriksa struktur yang dijalankan |
| `skills/sitasi` | Zotero dan BibTeX, kutipan dan parafrasa, gaya CSL, contoh format APA 7 yang dijalankan |
| `skills/telaah-literatur` | Aspek perbandingan, tabel bukti, tiga jenis kesenjangan, contoh pemeriksa kesenjangan yang dijalankan |
| `examples/riset-web/` | Pencarian pustaka Crossref tanpa kunci |
| `examples/ringkasan/` | Dokumen contoh 8 paragraf, perangkum ekstraktif, ringkasan akhir yang diperiksa manusia |
| `examples/sitasi/` | Berkas BibTeX 3 entri dan skrip format APA 7 |
| `examples/telaah-literatur/` | Tabel perbandingan 3 sumber dan pemeriksa kesenjangan |
| `examples/penulisan-teknis/` | Dokumen teknis contoh dan pemeriksa struktur |
| `examples/scripts/check-research-docs.py` | Pemeriksa contoh dan aturan tulisan repo ini |
| `mcp/` | Catatan MCP Tavily dan Exa |

## Aturan tulisan repo ini

Semua dokumen di repo ini mengikuti aturan yang sama, tanpa kecuali:

- Tanpa karakter em dash (U+2014) dan tanpa karakter en dash (U+2013). Pakai koma, titik, titik dua, atau tanda kurung.
- Titik koma seminimal mungkin.
- Tanpa emoji.
- Bahasa lugas, tanpa kata marketing hasil generate.
- Dokumen utama Bahasa Indonesia. SKILL.md boleh campur istilah Inggris yang lazim.

## Lisensi dan atribusi

Karya sendiri di repo ini berlisensi MIT, lihat `LICENSE`. Sumber luar
hanya ditautkan dengan nama repo, lisensi, dan commit terpin, lihat
`CURATION.md`. Tidak ada kode sumber luar yang disalin ke repo ini.
