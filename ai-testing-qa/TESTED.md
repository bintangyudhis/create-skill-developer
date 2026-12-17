# Hasil Tes

Semua tes di bawah ini benar-benar dijalankan di VM ini pada 13 Des 2026. Yang belum diuji diberi label `untested` beserta alasannya.

Lingkungan tes: Python 3.12.3, virtualenv `~/.venvs/qa-test` dengan pytest 9.2.0, httpx 0.29.0, coverage 7.18.0, dan pytest-cov terpasang. Node.js v24.22.1. Sistem Python VM tidak punya pytest, httpx, dan coverage, jadi virtualenv wajib dipakai.

## 1. Skrip pemeriksa contoh

Perintah yang dijalankan:

```bash
python3 examples/scripts/check-testing-qa.py
```

Hasil: semua pemeriksaan lolos, kode keluar 0. Yang diperiksa: tanpa em dash, en dash, dan emoji di berkas Markdown, LICENSE ada, README memuat panduan 5 menit, kelima skill punya frontmatter `name` dan `description`, dan pytest contoh memberi 23 passed.

## 2. Contoh unit test Python

Perintah yang dijalankan:

```bash
python3 -m pytest -q examples/unit-python/test_kalkulator.py
```

Hasil: 13 passed dalam 0.02 detik. Yang dites: tambah, bagi dengan nol, diskon dan kasus batasnya, pajak 11 persen, konversi kurs memakai mock HTTP, dan validasi sebelum panggilan HTTP.

## 3. Contoh API test

Perintah yang dijalankan:

```bash
python3 -m pytest -q examples/api-test/test_api.py
```

Hasil: 10 passed dalam 0.83 detik. Yang dites: health tanpa auth, daftar pengguna tanpa token ditolak 401, daftar dengan token lolos, skema detail pengguna, 404 untuk id tidak ada, 400 untuk id bukan angka, buat pengguna 201, validasi 422 untuk nama hilang dan email tidak valid, dan rute tidak dikenal 404.

Satu kegagalan sempat terjadi saat pengembangan: semua tes gagal dengan `httpx.InvalidURL: Invalid port` karena httpx membaca proxy dari environment dan meneruskan request localhost ke proxy. Perbaikan: `trust_env=False` pada client di `test_api.py`. Setelah perbaikan, 10 tes lolos. Jebakan ini didokumentasikan di skill api-test.

## 4. Coverage kalkulator

Perintah yang dijalankan:

```bash
python3 -m pytest -q --cov=kalkulator --cov-report=term examples/unit-python/test_kalkulator.py
```

Hasil: 13 passed, coverage kalkulator.py 100 persen (24 pernyataan, 0 terlewat). Catatan: pytest-cov tidak terpasang di awal dan perintah pertama gagal dengan `unrecognized arguments: --cov`, lalu dipasang dan jalan. Angka 100 persen ini jujur untuk modul demo kecil karena tiap tes memeriksa hasil dan error, tapi bukan target untuk proyek besar, lihat skill strategi-testing.

## 5. Contoh unit test JavaScript

Perintah yang dijalankan dari folder `examples/unit-js`:

```bash
npx vitest run
```

Hasil: 5 passed dalam 509 ms dengan Vitest 5.1.2. Yang dites: tambah, diskon, dan penolakan harga negatif serta persen di luar rentang.

Catatan: `npm install` gagal di VM ini dengan error `Cannot read properties of null (reading 'edgesOut')`, jadi tidak ada `node_modules` dan `package-lock.json` yang terpasang di repo. Tes jalan lewat `npx vitest run` memakai Vitest dari cache npx. `package.json` menyatakan Vitest ^5.0.0 sesuai versi yang benar-benar jalan.

## 6. Contoh uji beban Python

Perintah yang dijalankan, dengan server demo jalan di terminal lain:

```bash
python3 examples/api-test/server.py
python3 examples/load-test/beban.py
```

Hasil:

| Ukuran | Nilai |
|---|---|
| Total request | 100 |
| Sukses (200) | 100 |
| Gagal | 0 |
| Waktu total | 0.64 detik |
| Request per detik | 156.2 |
| Latensi median | 5.3 ms |
| Latensi p95 | 541.9 ms |
| Latensi maks | 614.7 ms |

Catatan: p95 541.9 ms jauh di atas median 5.3 ms karena request pertama menanggung biaya awal server demo. Itu pemanasan, bukan kapasitas server. Pada uji beban sungguhan, abaikan menit pertama atau jalankan pemanasan dulu sebelum mengukur.

## Untested

- Tes Playwright di `examples/e2e/login.spec.js`: Playwright dan browser Chromium tidak terpasang di VM ini, jadi tes tidak dijalankan dan halaman `login.html` hanya dibaca sebagai berkas, bukan dibuka di browser.
- Skrip k6 di `examples/load-test/beban-k6.js`: k6 tidak terpasang di VM ini, jadi skrip hanya diperiksa sebagai teks, bukan dijalankan.
- Schemathesis: tidak dipasang di VM ini, hanya dikurasi lewat API GitHub dan disebut di skill api-test sebagai referensi.
- Locust: tidak dipasang di VM ini, hanya dikurasi lewat API GitHub dan disebut di skill load-test sebagai alternatif k6.
- Cypress: tidak dipasang di VM ini, hanya dikurasi lewat API GitHub dan disebut di skill e2e-test sebagai alternatif Playwright.
- Jest: tidak dipasang di VM ini, hanya dikurasi lewat API GitHub dan disebut di skill unit-test sebagai alternatif Vitest.
- mutmut: tidak dipasang di VM ini, hanya dikurasi lewat API GitHub dan disebut di skill strategi-testing sebagai referensi.
- Bruno: tidak dipasang di VM ini, hanya dikurasi lewat API GitHub dan disebut di skill api-test sebagai referensi.
- Perintah `claude mcp add` untuk Playwright MCP: belum dijalankan, tidak ada Claude Code dan kunci MCP di VM ini.
