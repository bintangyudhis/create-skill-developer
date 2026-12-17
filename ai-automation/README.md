# ai-automation

Skill workflow n8n, scraping legal, workflow agent, otomasi tugas
harian, dan integrasi API siap pakai untuk agen coding: membangun
otomasi antar layanan tanpa server sendiri, mengambil data hanya dari
sumber yang mengizinkan, merancang agen multi langkah yang hasilnya
terverifikasi, merapikan tugas rutin dengan mode kering dulu, dan
menyambung dua layanan lewat API resmi dengan retry dan idempotensi.
Repo ini berisi lima skill, satu catatan MCP, dan lima contoh yang
benar-benar dijalankan di VM ini.

Dikurasi Yudhis (bintangyudhis). Lihat `CURATION.md` untuk skor dan
bukti tiap sumber. Lihat `TESTED.md` untuk hasil tes yang benar-benar
dijalankan di VM ini. Lihat `SCOPE-AND-ETHICS.md` untuk batas etika
yang mengikat semua contoh di repo ini.

## Kenapa repo ini layak dibangun

Otomasi dan scraping adalah area yang paling mudah melanggar aturan:
scraper yang mengabaikan robots.txt, workflow yang menyimpan token di
dalam JSON, dan agen yang mengarang hasil agar terlihat selesai. Repo
ini layak karena sumber utamanya lolos verifikasi langsung lewat API
GitHub pada 13 Des 2026: 26 repo terverifikasi ada, tidak archived,
lisensi jelas, dan push terakhir kurang dari 12 bulan. Lima contoh di
repo ini dijalankan sungguhan dan angkanya tercatat di `TESTED.md`,
bukan angka karangan. Yang tidak bisa dites di VM ini diberi label
`untested` beserta alasannya.

Tiga keputusan kurasi yang penting. Pertama, n8n berlisensi Sustainable
Use License, bukan MIT atau Apache, dan Activepieces, Windmill, serta
Inngest memakai lisensi campuran atau SSPL. Keempatnya hanya ditautkan
tanpa menyalin kode, jadi tidak ada kewajiban lisensi yang menular ke
repo ini. Kedua, dua calon sumber dibuang: `microsoft/autogen` karena
archived, dan `adriangb/scrapegraphai` karena 404. Ketiga, semua contoh
scraping memakai situs latihan milik sendiri atau API publik resmi
tanpa kunci, tidak pernah situs orang lain tanpa izin.

## Mulai dalam 5 menit

1. Pilih skill yang kamu butuhkan. Daftar lengkap ada di bawah.
2. Salin folder skill ke folder skill agenmu. Contoh Claude Code:

```bash
mkdir -p ~/.claude/skills
cp -r skills/workflow-n8n ~/.claude/skills/
cp -r skills/scraping-legal ~/.claude/skills/
cp -r skills/workflow-agent ~/.claude/skills/
cp -r skills/otomasi-tugas-harian ~/.claude/skills/
cp -r skills/integrasi-api ~/.claude/skills/
```

Untuk Cursor, salin isi tiap `SKILL.md` ke `.cursor/rules/` di
proyekmu. Detail lengkap ada di `setup.md`.

3. Jalankan agen contoh yang menghitung dan memverifikasi total:

```bash
python3 examples/workflow-agent/agent.py
```

Hasil yang benar: total Rp145000 dari 3 item, verifikasi lolos, dan
laporan ditulis ke `examples/workflow-agent/laporan.txt`.

4. Ambil satu post dari API publik tanpa kunci:

```bash
python3 examples/scraping-legal/scrape.py --api
```

Hasil yang benar: post id 1 dengan judul "sunt aut facere repellat
provident occaecati excepturi optio reprehenderit".

5. Jalankan pemeriksa contoh di repo ini:

```bash
python3 examples/scripts/check-automation.py
```

Hasil yang benar: semua pemeriksaan lolos dan kode keluar 0.

## Isi repo

| Folder | Isi |
|---|---|
| `skills/workflow-n8n` | Trigger, satu node satu perubahan, kredensial aman, error handling, contoh workflow JSON |
| `skills/scraping-legal` | API dulu, robots.txt, rate limit, contoh scraper latihan milik sendiri |
| `skills/workflow-agent` | Rencana tertulis, alat berbatas, verifikasi tiap langkah, contoh agen yang dijalankan |
| `skills/otomasi-tugas-harian` | Mode kering dulu, log tiap aksi, email jadwal notifikasi, contoh perapian berkas |
| `skills/integrasi-api` | Auth aman, retry, idempotensi, contoh klien melawan server tiruan lokal |
| `examples/workflow-n8n/` | Workflow n8n contoh 3 node dalam JSON yang valid |
| `examples/scraping-legal/` | Halaman latihan milik sendiri, robots.txt, dan scraper pustaka standar |
| `examples/workflow-agent/` | Agen contoh dengan rencana, alat, verifikasi, dan laporan |
| `examples/otomasi-harian/` | Skrip perapian berkas mode kering dan templat jadwal harian |
| `examples/integrasi-api/` | Server tiruan lokal dan klien retry plus idempotensi |
| `examples/scripts/check-automation.py` | Pemeriksa contoh dan aturan tulisan repo ini |
| `mcp/` | Catatan MCP n8n |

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
