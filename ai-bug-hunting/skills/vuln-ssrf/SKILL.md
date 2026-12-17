---
name: vuln-ssrf
description: Uji server-side request forgery di dalam scope resmi dan buktikan server mengambil URL yang kamu kendalikan tanpa menyentuh layanan internal. Pakai saat menemukan parameter URL, webhook, atau pratinjau tautan, dan saat perlu menulis dampak SSRF untuk laporan bounty.
---

# SSRF dari Sudut Pemburu Bug

SSRF terjadi bila server mengambil URL yang diberikan pengguna tanpa pembatasan. Penyerang mengarahkan server ke layanan internal yang seharusnya tidak bisa diakses dari luar.

Batas: hanya uji di lab sendiri atau di program bounty resmi. Buktikan dengan server yang kamu kendalikan sendiri, misalnya lab lokal atau webhook pribadimu. Jangan menyentuh metadata cloud, jangan memindai jaringan internal, jangan mengambil data layanan internal. Satu hit ke servermu sendiri sudah cukup sebagai bukti.

Sumber rujukan terverifikasi lewat API GitHub pada 2026-12-13, lihat `CURATION.md`: OWASP WSTG dan OWASP CheatSheetSeries.

## Langkah 1. Temukan parameter URL

Cari parameter yang berisi URL: `url`, `image`, `callback`, `webhook`, `fetch`, `preview`. Cek juga fitur yang mengambil konten luar, misalnya pratinjau tautan, impor dari URL, atau webhook.

## Langkah 2. Uji dengan server yang kamu kendalikan

Arahkan parameter ke server milikmu dan lihat apakah server target benar-benar memanggilnya. Catat alamat IP sumber dan header yang dikirim server target. Itu bukti server target yang melakukan request, bukan browsermu.

## Contoh input ke output nyata di lab repo ini

Jalankan lab dulu:

```bash
python3 examples/lab/lab.py
```

Server lab mengambil halaman lab sendiri:

```bash
curl -s "http://127.0.0.1:8766/fetch?url=http://127.0.0.1:8766/"
```

Output nyata dari tes di VM ini pada 2026-12-13, dipotong:

```text
<h1>Hasil fetch:</h1><pre><h1>Lab Bug Bounty Lokal</h1><p>Lab latihan di mesin sendiri. Lihat SCOPE-AND-ETHICS.md.</p>
```

Server mengambil URL yang diberikan dan menampilkan isinya. Itu bukti SSRF di lab ini.

Perintah penanda untuk layanan di luar lab:

```bash
curl -s -o /dev/null -w "HTTP %{http_code}\n" "http://127.0.0.1:8766/fetch?url=http://169.254.169.254/"
```

Output nyata:

```text
HTTP 400
```

Server lab menolak URL di luar lab. Perilaku tolak ini yang diharapkan dari perbaikan.

## Langkah 3. Bedakan SSRF buta dan SSRF terlihat

- Terlihat: respons berisi isi URL yang diambil. Bukti langsung.
- Buta: respons tidak berisi isi, tapi waktu respons atau kode status berubah mengikuti target. Buktikan dengan membandingkan respons ke host yang hidup dan host yang mati dari servermu sendiri. Jangan memakai alamat internal sebagai pembanding.

## Langkah 4. Tulis dampak

Dampak SSRF diukur dari apa yang bisa dicapai server target:

- Baca layanan internal: panel admin internal, basis data, antrean pesan.
- Baca metadata cloud: kredensial sementara di layanan cloud. Jangan pernah benar-benar mengambilnya di pengujian nyata. Cukup buktikan server bisa mencapai alamat metadata, lalu berhenti dan lapor.
- Pindai jaringan internal lewat respons waktu. Ini dilarang di hampir semua program, cek scope dulu.

Contoh kalimat dampak untuk laporan: "Parameter url membuat server mengambil URL apa pun yang diberikan. Server bisa diarahkan ke layanan internal yang tidak terekspos ke internet."

## Perbaikan yang disarankan

- Izinkan hanya domain yang jelas di allowlist, dan validasi ulang sesudah mengikuti redirect.
- Tolak alamat IP privat, loopback, dan link-local, termasuk hasil DNS yang mengarah ke sana. Cek ulang sesudah resolve DNS, bukan hanya string URL.
- Pisahkan layanan yang mengambil URL ke jaringan tanpa akses internal.
