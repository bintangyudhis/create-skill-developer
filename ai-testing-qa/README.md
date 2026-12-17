# ai-testing-qa

Skill unit test, e2e test, load test, API test, dan strategi testing siap pakai untuk agen coding: menulis tes yang membuktikan perilaku, bukan tes yang hanya menaikkan angka. Repo ini berisi lima skill, satu catatan MCP, dan empat contoh yang benar-benar dijalankan di VM ini.

Dikurasi Yudhis (bintangyudhis). Lihat `CURATION.md` untuk skor dan bukti tiap sumber. Lihat `TESTED.md` untuk hasil tes yang benar-benar dijalankan di VM ini.

## Kenapa repo ini layak dibangun

Testing adalah bagian yang paling mudah dikarang oleh AI: tes yang tidak pernah dijalankan, angka coverage yang dikutip tanpa konteks, dan klaim beban yang tidak pernah diukur. Repo ini layak karena sumber utamanya lolos verifikasi langsung lewat API GitHub pada 13 Des 2026: semua repo ada, tidak archived, lisensi jelas, dan push terakhir kurang dari 12 bulan. Empat contoh di repo ini dijalankan sungguhan dan angkanya tercatat di `TESTED.md`, bukan angka karangan. Yang tidak bisa dites di VM ini diberi label `untested` beserta alasannya.

Dua keputusan kurasi yang penting. Pertama, coverage.py pindah nama dan ditemukan lewat redirect API: `nedbat/coveragepy` sekarang `coveragepy/coveragepy` (3439 stars, Apache-2.0, push 12 Des 2026). Repo tetap aktif dan berlisensi terbuka, jadi tetap dipakai dengan nama barunya. Kedua, k6 berlisensi AGPL-3.0. Repo ini hanya menautkan k6 dan menulis skrip k6 sendiri dari dokumentasinya, tanpa menyalin kode k6, jadi tidak ada kewajiban AGPL yang menular ke repo ini. Bila kamu memodifikasi k6 sendiri dan menjalankannya sebagai layanan jaringan, baca kewajiban AGPL-3.0 dulu.

## Mulai dalam 5 menit

1. Pilih skill yang kamu butuhkan. Daftar lengkap ada di bawah.
2. Salin folder skill ke folder skill agenmu. Contoh Claude Code:

```bash
mkdir -p ~/.claude/skills
cp -r skills/unit-test ~/.claude/skills/
cp -r skills/e2e-test ~/.claude/skills/
cp -r skills/load-test ~/.claude/skills/
cp -r skills/api-test ~/.claude/skills/
cp -r skills/strategi-testing ~/.claude/skills/
```

Untuk Cursor, salin isi tiap `SKILL.md` ke `.cursor/rules/` di proyekmu. Detail lengkap ada di `setup.md`.

3. Jalankan contoh unit test dan API test dan lihat angka nyatanya:

```bash
python3 -m pytest -q examples/unit-python/test_kalkulator.py examples/api-test/test_api.py
```

Hasil yang benar: 23 passed, 13 unit test dan 10 API test. Angka lengkap ada di `TESTED.md`.

4. Jalankan pemeriksa contoh di repo ini:

```bash
python3 examples/scripts/check-testing-qa.py
```

Hasil yang benar: semua pemeriksaan lolos dan kode keluar 0.

5. Jalankan uji beban ringan ke server demo:

```bash
python3 examples/api-test/server.py
python3 examples/load-test/beban.py
```

Hasil yang benar: 100 request, 100 sukses, 156.2 request per detik, latensi median 5.3 ms.

## Isi repo

| Folder | Isi |
|---|---|
| `skills/unit-test` | Nama tes, arrange-act-assert, mock secukupnya, contoh pytest dan Vitest yang dijalankan |
| `skills/e2e-test` | Skenario pengguna, selektor stabil, auto waiting, contoh Playwright dan halaman login |
| `skills/load-test` | Skenario naik bertahap, metrik p95 dan error rate, contoh beban Python yang dijalankan dan skrip k6 |
| `skills/api-test` | Status, skema, auth, edge case, contoh httpx dan pytest yang dijalankan ke server demo |
| `skills/strategi-testing` | Piramida tes, coverage yang jujur, tes rapuh, mutation testing |
| `examples/unit-python/` | Kalkulator contoh dan 13 unit test pytest |
| `examples/unit-js/` | Kalkulator JS dan 5 tes Vitest |
| `examples/api-test/` | Server demo tanpa dependensi luar dan 10 API test |
| `examples/load-test/` | Skrip beban Python dan skrip k6 |
| `examples/e2e/` | Halaman login contoh dan tes Playwright |
| `examples/scripts/check-testing-qa.py` | Pemeriksa contoh dan aturan tulisan repo ini |
| `mcp/` | Catatan MCP Playwright |

## Aturan tulisan repo ini

Semua dokumen di repo ini mengikuti aturan yang sama, tanpa kecuali:

- Tanpa karakter em dash (U+2014) dan tanpa karakter en dash (U+2013). Pakai koma, titik, titik dua, atau tanda kurung.
- Titik koma seminimal mungkin.
- Tanpa emoji.
- Bahasa lugas, tanpa kata marketing hasil generate.
- Dokumen utama Bahasa Indonesia. SKILL.md boleh campur istilah Inggris yang lazim.

Skrip `examples/scripts/check-testing-qa.py` memeriksa aturan ini pada berkas Markdown repo ini. Bila ada satu dokumen di repo ini yang melanggar aturan di atas, itu kegagalan. Laporkan sebagai issue.

## Sumber

Sumber utama, lengkap dengan skor dan commit terpin, ada di `CURATION.md`:

- pytest (`pytest-dev/pytest`, MIT), Vitest (`vitest-dev/vitest`, MIT), Jest (`jestjs/jest`, MIT), Playwright (`microsoft/playwright`, Apache-2.0), Cypress (`cypress-io/cypress`, MIT), k6 (`grafana/k6`, AGPL-3.0), Locust (`locustio/locust`, MIT), httpx (`encode/httpx`, BSD-3-Clause), Schemathesis (`schemathesis/schemathesis`, MIT), coverage.py (`coveragepy/coveragepy`, Apache-2.0), pytest-cov (`pytest-dev/pytest-cov`, MIT), mutmut (`boxed/mutmut`, BSD-3-Clause), Bruno (`usebruno/bruno`, MIT).
- MCP: Playwright MCP (`microsoft/playwright-mcp`, Apache-2.0).

Karya di repo ini memakai lisensi MIT, lihat `LICENSE`. Kode contoh ditulis dari dokumentasi sumber di atas, bukan dari ingatan, dan tiap sumber dicantumkan beserta lisensinya.
