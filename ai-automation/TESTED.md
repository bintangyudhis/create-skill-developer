# Hasil Tes

Semua tes di bawah ini benar-benar dijalankan di VM ini pada 13 Des
2026. Yang belum diuji diberi label `untested` beserta alasannya.

Lingkungan tes: Python 3.12.3, pustaka standar saja, tanpa dependensi
tambahan.

## 1. Skrip pemeriksa contoh

Perintah yang dijalankan:

```bash
python3 examples/scripts/check-automation.py
```

Hasil: semua pemeriksaan lolos, kode keluar 0. Yang diperiksa: tanpa
em dash, en dash, dan emoji di semua berkas Markdown, LICENSE ada,
README memuat panduan 5 menit, kelima skill punya frontmatter `name`
dan `description`, workflow contoh punya 3 node dimulai Manual
Trigger, dan keenam contoh Python bisa dikompilasi.

## 2. Agen workflow contoh

Perintah yang dijalankan:

```bash
python3 examples/workflow-agent/agent.py
```

Hasil: agen membaca rencana, menjumlahkan angka [45000, 52000,
48000] menjadi total 145000, memverifikasi total dengan penjumlahan
ulang, lalu menulis laporan ke `examples/workflow-agent/laporan.txt`
dengan isi "Total: Rp145000" dan "Item: 3".

## 3. Scraping halaman latihan milik sendiri

Perintah yang dijalankan:

```bash
cd examples/scraping-legal
python3 -m http.server 8000
python3 scrape.py http://127.0.0.1:8000/practice-site.html
```

Hasil: scraper memeriksa `robots.txt` yang berisi `Allow: /`,
menunggu satu detik, lalu mencetak "Judul: Situs Latihan Milik
Sendiri" dan "Heading: Harga Kopi Latihan".

## 4. API publik JSONPlaceholder tanpa kunci

Perintah yang dijalankan:

```bash
python3 examples/scraping-legal/scrape.py --api
```

Hasil: post id 1, userId 1, judul "sunt aut facere repellat
provident occaecati excepturi optio reprehenderit". Perintah yang
sama lewat klien integrasi API (`client.py --api`) memberi hasil
yang sama.

## 5. Klien integrasi API: retry dan idempotensi

Perintah yang dijalankan, dengan `mock_server.py` jalan di terminal
lain:

```bash
python3 examples/integrasi-api/client.py
```

Hasil: percobaan pertama gagal dengan status 500, klien menunggu 1
detik lalu mencoba lagi dan berhasil dengan status 201 dan id order
1. Pengiriman ulang dengan kunci idempotensi yang sama mengembalikan
status 200 dan id order 1 yang sama. Pesan akhir: "Lolos: satu order
untuk satu kunci idempotensi".

## 6. Perapian berkas tugas harian

Perintah yang dijalankan di folder `/tmp/contoh-unduhan` berisi
`catatan.md`, `foto.jpg`, dan `halaman.html`:

```bash
python3 examples/otomasi-harian/rapikan.py /tmp/contoh-unduhan
python3 examples/otomasi-harian/rapikan.py /tmp/contoh-unduhan --jalankan
```

Hasil: mode kering mencetak 3 rencana tanpa memindahkan apa pun.
Mode nyata memindahkan ketiganya: `catatan.md` ke `Dokumen/`,
`foto.jpg` ke `Gambar/`, dan `halaman.html` ke `Lainnya/` karena
ekstensi `.html` belum masuk peta folder di skrip. Itu perilaku
skrip yang tercatat, bukan kegagalan.

## 7. Yang masih untested

| Item | Alasan |
|---|---|
| n8n dan workflow contoh di n8n nyata | Tidak ada n8n yang jalan di VM ini |
| Perintah `claude mcp add` untuk n8n MCP | Tidak ada n8n yang jalan dan tidak ada API key di VM ini |
| Scrapy, Trafilatura, dan Playwright | Belum dipasang di VM ini |
| Firecrawl | Butuh kunci API atau Docker untuk self-host |
| LangGraph, CrewAI, smolagents, OpenAI Agents SDK, Google ADK, Pydantic AI, dan LangChain | Butuh kunci API model dan pemasangan dependensi |
| Airflow, Prefect, Dagster, Trigger.dev, Temporal, Ansible, dan Rundeck | Butuh server, Docker, atau pemasangan dependensi |
| `requests`, `httpx`, dan Tenacity sebagai dependensi | Belum dipasang sebagai dependensi contoh, contoh memakai pustaka standar |
| Activepieces, Windmill, dan Inngest | Hanya ditautkan, tanpa contoh yang dijalankan di VM ini |
