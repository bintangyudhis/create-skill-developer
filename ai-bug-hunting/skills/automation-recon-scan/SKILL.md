---
name: automation-recon-scan
description: Rangkai tool recon dan pemindaian jadi satu alur otomatis di dalam scope resmi, lalu parse hasilnya jadi daftar temuan. Pakai saat perlu mengulang scan yang sama ke banyak target in scope, dan saat perlu mengubah output mentah nuclei dan httpx jadi daftar yang bisa dibaca manusia.
---

# Otomasi Recon dan Pemindaian

Otomasi mengulang langkah yang sama tanpa melewatkan target. Rantai di sini: subfinder cari subdomain, httpx saring yang hidup, katana kumpulkan endpoint, nuclei pindai pola celah, skrip parser ubah JSONL jadi daftar temuan.

Batas: hanya target in scope di program bounty resmi atau lab sendiri. Jangan otomasi serangan di luar scope. Jangan jalankan scan berat yang mengganggu layanan. Simpan hasil scan di berkas lokal, jangan dibagikan ke luar tim.

Sumber rujukan terverifikasi lewat API GitHub pada 2026-12-13, lihat `CURATION.md`: subfinder, httpx, katana, nuclei, nuclei-templates.

## Rantai tool

```bash
subfinder -d contoh.com -silent -o subdomain.txt
httpx -l subdomain.txt -silent -o hidup.txt
katana -list hidup.txt -silent -o endpoint.txt
nuclei -l hidup.txt -jsonl -o hasil-nuclei.jsonl
python3 examples/scripts/parse-findings.py hasil-nuclei.jsonl > temuan.md
```

Tiap tahap memakai output tahap sebelumnya. Bila satu tahap kosong, berhenti dan periksa sebelum lanjut. Scan kosong yang diteruskan hanya menghasilkan laporan kosong.

## Contoh input ke output nyata di lab repo ini

Jalankan lab dulu:

```bash
python3 examples/lab/lab.py
```

Pindai lab dengan template lokal:

```bash
nuclei -u http://127.0.0.1:8766 -t examples/templates/lab-reflected-xss.yaml -jsonl -o hasil-nuclei.jsonl
```

Hasil nyata dari tes di VM ini pada 2026-12-13: satu baris JSONL, template `lab-reflected-xss`, severity `info`, matched di `http://127.0.0.1:8766/search?q=XSSMARKER123`.

Parse jadi daftar temuan:

```bash
python3 examples/scripts/parse-findings.py hasil-nuclei.jsonl
```

Output nyata:

```text
# Daftar Temuan

Total: 1 temuan unik.

## 1. Lab Reflected XSS Marker [info]

Template: lab-reflected-xss
URL: http://127.0.0.1:8766/search?q=XSSMARKER123
Deskripsi: Cek penanda tercermin di respons lab lokal. Hanya untuk lab sendiri.
Reproduksi: `curl -X 'GET' -d '' -H 'Accept: */*' -H 'Accept-Language: en' -H 'User-Agent: Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36' 'http://127.0.0.1:8766/search?q=XSSMARKER123'`
```

Skrip mengurutkan temuan dari severity tertinggi ke terendah dan menghapus duplikat yang matched di URL yang sama. Uji duplikat di VM ini: dua baris JSONL yang sama menghasilkan tetap 1 temuan unik.

## Skrip parser di repo ini

Berkas `examples/scripts/parse-findings.py` hanya memakai stdlib Python. Cara pakai:

```bash
python3 examples/scripts/parse-findings.py hasil-nuclei.jsonl > temuan.md
```

Skrip melewati baris yang bukan JSON dan menulis peringatan ke stderr. Skrip tidak mengubah berkas hasil scan.

## Aturan jalan yang aman

- Satu target, satu run. Jangan mencampur hasil dua program dalam satu berkas.
- Batasi konkurensi di target nyata, misalnya `-c 10` di nuclei, supaya layanan tidak terbebani.
- Perbarui template nuclei secara berkala dengan `nuclei -update-templates`, dan catat tanggal update di laporan.
- Verifikasi tiap temuan otomatis secara manual sebelum masuk laporan. Template bisa salah positif. Skill `report-writing` menjelaskan cara menulis hasil verifikasi itu.
- Jangan memasukkan template yang menyerang layanan atau mengambil data. Pakai severity dan kategori template yang sesuai scope.

## Contoh skrip shell lengkap

Simpan sebagai `scan.sh` di folder kerja, bukan di repo, dan isi domain dari scope:

```bash
#!/bin/bash
DOMAIN="$1"
subfinder -d "$DOMAIN" -silent -o subdomain.txt
httpx -l subdomain.txt -silent -o hidup.txt
nuclei -l hidup.txt -jsonl -o hasil-nuclei.jsonl
python3 parse-findings.py hasil-nuclei.jsonl > temuan.md
echo "Selesai. Lihat temuan.md"
```

Jalankan dengan `bash scan.sh contoh.com`. Ganti `contoh.com` dengan domain in scope.
