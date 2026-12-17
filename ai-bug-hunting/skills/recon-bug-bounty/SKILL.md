---
name: recon-bug-bounty
description: Recon bug bounty di dalam scope program resmi: cari subdomain, endpoint, dan tech stack dengan tool open source. Pakai saat mulai menguji target yang sudah masuk scope, sebelum menyentuh celah apa pun, dan saat perlu memetakan permukaan serang tanpa keluar scope.
---

# Recon Bug Bounty

Recon memetakan apa yang boleh diuji. Tanpa recon, pengujian menembak buta dan mudah keluar scope. Semua perintah di sini hanya jalan di domain yang tertulis di scope program. Bila domain tidak ada di scope, berhenti.

Batas: hanya program bug bounty resmi atau sistem dengan izin tertulis. Jangan scan target tanpa izin. Jangan pakai hasil recon untuk menyerang di luar scope.

Sumber rujukan terverifikasi lewat API GitHub pada 2026-12-13, lihat `CURATION.md`: subfinder, httpx, katana, dnsx, gau, naabu.

## Langkah 1. Baca scope dulu

Catat domain in scope, domain out of scope, dan hal yang dilarang. Skill `scope-reading` menjelaskan cara membacanya. Recon yang baik tidak pernah melewati daftar ini.

## Langkah 2. Enumerasi subdomain dengan subfinder

```bash
subfinder -d contoh.com -o subdomain.txt
```

Contoh bentuk output, dari daftar domain hasil enumerasi:

```text
api.contoh.com
app.contoh.com
staging.contoh.com
```

Subfinder pasif, ia bertanya ke sumber publik, bukan ke server target langsung. Itu cara paling aman untuk mulai.

## Langkah 3. Cek subdomain hidup dengan httpx

```bash
httpx -l subdomain.txt -status-code -title -tech-detect -o hidup.txt
```

Output nyata dari tes di VM ini pada 2026-12-13, ke lab lokal:

```bash
/tmp/httpx-bin/httpx -u http://127.0.0.1:8766 -title -status-code -tech-detect -silent
```

```text
http://127.0.0.1:8766 [200] [Python:3.12.3]
```

Bentuk JSON, dari tes yang sama:

```json
{"url": "http://127.0.0.1:8766/", "scheme": "http", "webserver": "BaseHTTP/0.6 Python/3.12.3", "tech": ["Python:3.12.3"], "status_code": 200, "content_length": 316}
```

Kolom `tech` memberi tahu stack target. Stack menentukan jenis celah yang dicari di langkah berikut.

## Langkah 4. Kumpulkan URL lama dengan gau

```bash
gau contoh.com > url-lama.txt
```

gau mengambil URL dari arsip publik seperti Wayback Machine. URL lama sering menyimpan endpoint yang sudah tidak tertaut di halaman utama, misalnya API versi lama atau halaman admin.

## Langkah 5. Crawl situs dengan katana

```bash
katana -u https://app.contoh.com -o crawl.txt
```

Katana mengikuti tautan dan form di situs target. Batasi crawl ke domain in scope dengan flag `-aff` bila perlu, dan jangan crawl halaman yang memicu aksi tulis seperti hapus atau kirim form.

## Langkah 6. Periksa DNS dan port dengan dnsx dan naabu

```bash
dnsx -l subdomain.txt -a -resp
naabu -host app.contoh.com -top-ports 100
```

dnsx memastikan record DNS tiap subdomain. naabu memindai port terbuka. Port terbuka yang tidak biasa, misalnya panel admin di port aneh, dicatat sebagai permukaan serang, bukan langsung diserang. Pindai port hanya bila program mengizinkan. Beberapa program melarang pemindaian port, cek scope dulu.

## Contoh alur lengkap

Input: domain `contoh.com` sudah in scope di HackerOne.

```bash
subfinder -d contoh.com -o subdomain.txt
httpx -l subdomain.txt -status-code -title -tech-detect -o hidup.txt
gau contoh.com > url-lama.txt
katana -u https://app.contoh.com -o crawl.txt
```

Output akhir: `hidup.txt` berisi daftar host hidup dengan status dan stack, `url-lama.txt` berisi endpoint lama, `crawl.txt` berisi endpoint aktif. Ketiga berkas ini jadi masukan skill `automation-recon-scan` dan skill celah seperti `vuln-idor` dan `vuln-xss`.

## Yang tidak dilakukan di recon

- Tidak memindai domain out of scope walau satu subdomainnya terlihat menarik.
- Tidak mengirim request yang mengubah data, misalnya POST tanpa membaca form dulu.
- Tidak memakai hasil recon untuk mengakses data pengguna lain.
