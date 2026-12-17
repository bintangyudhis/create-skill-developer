---
name: api-behavior-analysis
description: "Analisis API dan perilaku fitur dari dokumentasi resmi, OpenAPI, atau traffic milik sendiri. Petakan endpoint, payload, dan aturan bisnis sebelum menulis kode. Pakai saat pengguna memberi dokumentasi API, berkas OpenAPI, atau akses ke sistem milik sendiri dan minta dipetakan perilakunya. Hanya untuk API publik berlisensi terbuka atau sistem milik sendiri. Jangan pakai untuk mengambil data pengguna lain atau melewati perlindungan API."
---

# Analisis API dan Perilaku Fitur

## Batas etika

Skill ini hanya dipakai untuk dokumentasi resmi, spesifikasi OpenAPI publik, atau traffic dari sistem milik sendiri. Jangan menganalisis API dengan kredensial orang lain, jangan mengambil data pengguna lain, dan jangan melewati rate limit, login, paywall, atau bot wall. Bila referensi adalah layanan nyata, tulis dulu dasar izinnya. Lihat `SCOPE-AND-ETHICS.md` di repo ai-clone-backend.

## 1. Kumpulkan sumber yang sah

Sumber yang boleh dipakai, urut dari yang paling kuat:

- Berkas OpenAPI atau Swagger resmi dari pemilik API.
- Dokumentasi resmi di situs pemilik API.
- Traffic HTTP dari aplikasi dan server milik sendiri.
- Respons API publik tanpa login yang memang dibuka untuk umum.

Catat tiap sumber dengan URL dan tanggal akses. Bila sumber tidak punya dasar izin yang jelas, berhenti dan tanya pengguna.

## 2. Petakan endpoint

Buat tabel endpoint dari sumber di atas. Kolom wajib: method, path, auth, request body, response sukses, response gagal.

Contoh dari API toko buku di repo ini, lihat `examples/bookstore-api/openapi.yaml`:

| Method | Path | Auth | Sukses | Gagal |
|---|---|---|---|---|
| GET | /books | tidak | 200, daftar buku | 500 |
| GET | /books/{id} | tidak | 200, satu buku | 404 |
| POST | /books | token | 201, buku baru | 400, 401 |
| PUT | /books/{id} | token | 200, buku diubah | 400, 401, 404 |
| DELETE | /books/{id} | token | 204 | 401, 404 |
| POST | /orders | token | 201, order baru | 400, 401, 422 |

Jangan menebak endpoint yang tidak ada di sumber. Endpoint yang tidak terbukti ditulis sebagai belum terkonfirmasi, bukan ditulis seolah ada.

## 3. Petakan payload dan aturan bisnis

Untuk tiap endpoint, tulis:

- Field wajib dan field opsional, beserta tipenya.
- Aturan validasi: panjang, rentang, format, nilai yang ditolak.
- Aturan bisnis yang terlihat dari perilaku: contoh stok berkurang saat order dibuat, harga dihitung dari harga satuan kali jumlah, order gagal bila stok kurang.

Contoh aturan dari API contoh repo ini:

- `POST /orders` menolak dengan 422 bila jumlah melebihi stok.
- `POST /orders` mengurangi stok buku sebesar jumlah yang dipesan, dalam satu transaksi.
- `POST /books` menolak dengan 400 bila harga negatif atau judul kosong.
- `GET /books` mendukung filter `author` dan paging `limit` dan `offset`.

Aturan yang hanya ditebak ditulis sebagai dugaan dan wajib dites lewat tes kontrak.

## 4. Tulis spesifikasi

Tulis hasil pemetaan ke `templates/endpoint-spec.md`, satu berkas per endpoint atau per kelompok kecil. Spesifikasi ini menjadi acuan skill `endpoint-auth-queue-design` dan `contract-testing`. Bila spesifikasi berubah, ubah berkas ini dulu, baru ubah kode.

## 5. Periksa dengan alat

Tool open source yang terverifikasi di `CURATION.md`:

- OpenAPI Generator (`OpenAPITools/openapi-generator`, Apache-2.0, 26903 stars, commit `62ebc5791019`): generate klien atau server stub dari berkas OpenAPI. Stub yang dihasilkan wajib dibaca dan disesuaikan, jangan dipakai mentah.
- Swagger UI (`swagger-api/swagger-ui`, Apache-2.0, 29113 stars, commit `3ff8bf610f65`): tampilkan dan jelajahi berkas OpenAPI di browser.
- Hoppscotch (`hoppscotch/hoppscotch`, MIT, 81103 stars, commit `f690151d3f26`) dan Bruno (`usebruno/bruno`, MIT, 48857 stars, commit `9c3f52428c13`): kirim request ke API contoh dan simpan koleksi request sebagai bukti perilaku.
- Skrip repo ini `examples/scripts/validate-openapi.py`: periksa struktur berkas OpenAPI contoh. Hasil di VM ini: 6 endpoint, 5 skema, 0 kesalahan struktur.

## Contoh input ke output nyata

Input: berkas `examples/bookstore-api/openapi.yaml` di repo ini, spesifikasi OpenAPI 3.1 untuk API toko buku contoh milik sendiri.

Output: tabel endpoint di atas, aturan bisnis empat butir, dan spesifikasi per endpoint di `examples/bookstore-api/README.md`. Skrip validasi membuktikan berkas terbaca dan strukturnya lengkap. Tes kontrak di skill `contract-testing` membuktikan perilaku server contoh sama dengan spesifikasi: 14 tes lolos, 0 gagal.

## Yang tidak boleh dilakukan skill ini

- Menebak endpoint, field, atau aturan yang tidak ada buktinya.
- Mengirim request ke API produksi orang lain untuk memancing perilaku tersembunyi.
- Menyimpan respons API yang berisi data pengguna nyata.
- Mengaku analisis selesai bila masih ada endpoint belum terkonfirmasi.
