---
name: scraping-legal
description: "Mengambil data dari API publik resmi dan halaman yang mengizinkan, dengan hormat pada robots.txt, rate limit, dan syarat layanan. Pakai saat pengguna minta data dari web, dan tolak bila targetnya memakai login, paywall, CAPTCHA, atau proteksi bot."
---

# Scraping Legal

Sumber: `scrapy/scrapy` (BSD-3-Clause, commit `d890731bd74d`), `adbar/trafilatura` (Apache-2.0, commit `16b6fdf4a27a`), `microsoft/playwright` (Apache-2.0, commit `dcbcc870499b`), `mendableai/firecrawl` (AGPL-3.0, commit `97f726cb4723`), `psf/requests` (Apache-2.0, commit `76dfda3dbbe3`), `encode/httpx` (BSD-3-Clause, commit `e347fb5e93b9`). Detail skor ada di `CURATION.md`. Firecrawl hanya ditautkan tanpa salin kode karena lisensinya AGPL-3.0.

## 1. Aturan etika, dibaca dulu sebelum baris kode pertama

Aturan ini mengikat semua contoh di repo ini dan dirinci di `SCOPE-AND-ETHICS.md`:

- Patuhi `robots.txt` dan syarat layanan situs. Bila `robots.txt` melarang jalur itu, jangan ambil.
- Jangan melewati proteksi bot, CAPTCHA, login, atau paywall. Bila datanya ada di balik login atau bayar, itu bukan target scraping.
- Jangan mengambil data pribadi atau data berhak cipta. Nama, email, nomor telepon, dan isi artikel berhak cipta bukan bahan scraping.
- Pakai API publik resmi dulu. Scraping HTML adalah jalan terakhir, bukan jalan pertama.
- Beri jeda antar request, kenali dirimu lewat User-Agent yang jujur, dan berhenti saat server menjawab 429 atau 403.

Bila sebuah sumber mengarah ke bypass proteksi atau pengambilan data tanpa izin, buang sumber itu dan catat di `CURATION.md`. Repo ini membuang `adriangb/scrapegraphai` karena repo itu 404, dan membuang `microsoft/autogen` dari daftar sumber otomasi karena archived.

## 2. Cek API resmi dulu

Sebelum menulis scraper, cari dokumentasi API resmi targetnya. API resmi memberi struktur data yang stabil, batas pemakaian yang jelas, dan izin yang jelas. Contoh nyata di repo ini memakai API publik JSONPlaceholder tanpa kunci:

```bash
curl -s https://jsonplaceholder.typicode.com/posts/1
```

Hasil yang benar: satu objek JSON dengan `userId` 1, `id` 1, dan judul "sunt aut facere repellat provident occaecati excepturi optio reprehenderit". Perintah ini teruji jalan di VM ini, lihat `TESTED.md`.

## 3. Baca robots.txt sebelum request pertama

Pakai `urllib.robotparser` dari pustaka standar Python. Polanya ada di `examples/scraping-legal/scrape.py`. Bila parser menjawab tidak boleh, berhenti dan laporkan. Jangan mencari celah dengan mengganti User-Agent atau jalur.

## 4. Ambil sedikit, beri jeda, simpan mentahnya

- Satu request per detik sudah cukup untuk sebagian besar situs latihan. Untuk situs nyata, ikuti jeda yang diminta di dokumentasi atau `robots.txt`.
- Simpan respons mentah ke berkas sebelum diolah. Bila parser berubah, data mentah masih bisa diolah ulang tanpa request baru.
- Ambil hanya field yang dibutuhkan. Mengambil seluruh halaman lalu membuang 95 persen isinya adalah pemborosan beban server.

Contoh nyata di repo ini, `examples/scraping-legal/scrape.py`: memeriksa `robots.txt`, menunggu satu detik, mengambil halaman latihan milik sendiri, lalu mencetak judul dan heading. Halaman latihannya adalah `examples/scraping-legal/practice-site.html` di repo ini sendiri, bukan situs orang lain. Hasil tesnya ada di `TESTED.md`.

## 5. Pilih alat sesuai kebutuhan

- Halaman statis dan API: `requests` atau `httpx`, cukup dan ringan.
- Banyak halaman dengan antrean dan retry: Scrapy, sudah punya antrean, retry, dan aturan robots bawaan.
- Teks utama artikel tanpa menu dan iklan: Trafilatura, mengubah HTML menjadi teks bersih.
- Halaman yang butuh JavaScript: Playwright, membuka browser sungguhan. Pakai ini hanya bila datanya memang tidak ada di HTML awal atau API.
- Halaman yang butuh dibaca penuh menjadi Markdown: Firecrawl. Butuh kunci API atau Docker untuk self-host.

## 6. Batas alat

Scrapy, Trafilatura, dan Playwright masih `untested` di VM ini karena belum dipasang. Yang teruji jalan adalah skrip pustaka standar di `examples/scraping-legal/scrape.py` dan panggilan API JSONPlaceholder tanpa kunci. Firecrawl masih `untested` karena butuh kunci API atau Docker.
