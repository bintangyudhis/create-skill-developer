---
name: recon-enumeration
description: Kumpulkan informasi dan petakan permukaan serangan target yang kamu miliki atau yang sudah memberi izin tertulis. Pakai saat perlu enumerasi subdomain dengan subfinder, cek host hidup dengan httpx, dan enumerasi path dengan ffuf, lalu memilah hasil menjadi daftar target yang layak diuji.
---

# Recon dan Enumerasi

Recon menjawab pertanyaan: apa saja yang terekspos, sebelum menguji satu celah pun. Recon pasif dulu, baru aktif, dan hanya di dalam scope.

Sumber tool terverifikasi lewat API GitHub pada 2026-12-13, lihat `CURATION.md`: subfinder, httpx, ffuf.

## Aturan

- Hanya target di scope. Jangan enumerasi domain yang bukan milikmu.
- Simpan hasil mentah di satu folder per target, supaya bisa dirujuk di laporan.
- Satu subdomain atau satu path yang terbuka bukan temuan. Temuan adalah celah yang terbukti, lihat skill lain di repo ini.

## Enumerasi subdomain: subfinder

```bash
subfinder -d lab.local -o subdomains.txt
```

Baca hasilnya: tiap baris satu subdomain. Buang yang sudah tidak aktif pada langkah httpx.

## Cek host hidup: httpx

```bash
httpx -l subdomains.txt -o live.txt
```

Tambahkan `-status-code -title` bila perlu judul halaman untuk memilah cepat. Host yang menjawab 200 atau 401 tetap dicatat. Host yang timeout dicatat sebagai tidak merespons, bukan sebagai aman.

## Enumerasi path: ffuf

ffuf menebak path dengan wordlist. Pakai wordlist umum dan target lokal saja.

```bash
ffuf -u http://127.0.0.1:8765/FUZZ -w wordlist.txt -mc 200,301,302,403
```

Keterangan: `-mc` berarti hanya tampilkan status code yang disebut. Status 403 tetap menarik, karena menandakan path itu ada tapi dibatasi.

## Contoh input ke output

Input: lab lokal di `http://127.0.0.1:8765/` dan wordlist berisi `search`, `user`, `fetch`, `login`, `admin`.

Perintah:

```bash
ffuf -u http://127.0.0.1:8765/FUZZ -w wordlist.txt -mc 200,301,302,403
```

Output yang diharapkan dari pola di atas (ffuf tidak dijalankan di VM ini, lihat `TESTED.md`):

```text
search  [Status: 200]
user    [Status: 200]
fetch   [Status: 200]
login   [Status: 200]
admin   [Status: 404, tidak tampil bila -mc di atas dipakai]
```

Artinya empat path latihan ditemukan. Path `admin` tidak ada di lab ini, jadi tidak masuk daftar uji.

## Contoh alur penuh di lab

```bash
python3 examples/lab/lab.py &
curl -s http://127.0.0.1:8765/ | grep -o 'href="[^"]*"' 
```

Output nyata dari lab ini:

```text
href="/search?q=test"
href="/user?id=1"
href="/fetch?url=http://127.0.0.1:8765/"
href="/login"
```

Empat endpoint ini yang diuji di skill berikutnya. Bila targetmu Juice Shop lokal, ganti alamatnya ke `http://127.0.0.1:3000` dan ulangi langkah yang sama.

## Cara memilah hasil

1. Kelompokkan per host, lalu per path.
2. Tandai path yang butuh login dan yang terbuka tanpa login.
3. Tandai teknologi yang terlihat dari header atau judul halaman.
4. Buat daftar uji dari path yang terbuka dan yang menerima input, karena di situlah celah input biasanya ada.

## Batas

- Perintah subfinder, httpx, dan ffuf di atas ditulis dari dokumentasi resmi tiap tool. Binary ketiganya tidak dipasang di VM ini, lihat `TESTED.md`.
- Recon pada target orang lain tanpa izin adalah serangan, bukan tes.
- Wordlist besar dan scan agresif bisa membanjiri log target. Di lab sendiri tidak masalah, di sistem orang lain dilarang bila tidak tertulis di scope.
