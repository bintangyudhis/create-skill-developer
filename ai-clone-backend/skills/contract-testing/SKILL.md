---
name: contract-testing
description: "Tes kontrak: cara memastikan perilaku tiruan sama dengan spesifikasi, lewat tes API, skema respons, dan status code. Pakai saat implementasi sudah ada dan pengguna minta dibuktikan perilakunya sama dengan spesifikasi, atau saat spesifikasi berubah dan pengguna minta dicek apa yang pecah. Hanya untuk sistem milik sendiri atau sistem contoh."
---

# Tes Kontrak

## Batas etika

Tes kontrak dijalankan terhadap sistem milik sendiri atau sistem contoh di repo ini. Jangan menjalankan tes beban atau tes probing terhadap API produksi orang lain. Lihat `SCOPE-AND-ETHICS.md` di repo ai-clone-backend.

## 1. Tulis kontrak dari spesifikasi

Kontrak adalah daftar pernyataan yang bisa dites, diambil dari `templates/endpoint-spec.md`. Satu pernyataan satu perilaku. Contoh kontrak API toko buku:

- `GET /books` kembalikan 200 dan daftar berisi objek dengan field `id`, `title`, `author`, `price_cents`, `stock`.
- `GET /books/999999` kembalikan 404.
- `POST /books` tanpa token kembalikan 401.
- `POST /books` dengan harga negatif kembalikan 400.
- `POST /orders` dengan jumlah melebihi stok kembalikan 422 dan stok tidak berubah.
- `POST /orders` yang sukses kembalikan 201 dan stok berkurang sebesar jumlah.

Kontrak ditulis sebelum implementasi selesai, bukan sesudah. Bila implementasi lolos semua kontrak, perilaku dinyatakan sama dengan spesifikasi.

## 2. Periksa tiga hal di tiap respons

Tiap tes memeriksa tiga hal, bukan hanya status code:

1. Status code sama dengan spesifikasi.
2. Struktur body sama dengan skema: field wajib ada, tipe benar, field yang tidak dikenal tidak muncul diam diam.
3. Efek samping benar: data di database berubah sesuai aturan, atau tidak berubah bila request gagal.

Contoh dari tes kontrak repo ini, `examples/bookstore-api/contract-test.py`: tes order melebihi stok memeriksa status 422, lalu membaca ulang buku dan memastikan stok tetap sama seperti sebelum request. Tes tanpa pemeriksaan efek samping tidak dihitung sebagai tes kontrak.

## 3. Jalankan tes kontrak contoh

Server contoh memakai pustaka standar Python saja dan SQLite di memori. Jalankan dari root repo:

```bash
python3 examples/bookstore-api/server.py &
python3 examples/bookstore-api/contract-test.py
```

Hasil di VM ini: 14 tes lolos, 0 gagal. Rinciannya ada di `examples/bookstore-api/README.md` dan `TESTED.md`. Tes memakai `jsonschema` untuk memeriksa struktur respons terhadap skema di `examples/bookstore-api/openapi.yaml`.

Skrip validasi struktur OpenAPI:

```bash
python3 examples/scripts/validate-openapi.py examples/bookstore-api/openapi.yaml
```

Hasil di VM ini: 6 endpoint, 5 skema, 0 kesalahan struktur.

## 4. Periksa dengan alat

Tool tes kontrak yang terverifikasi di `CURATION.md`:

- Schemathesis (`schemathesis/schemathesis`, MIT, 3889 stars, commit `fe4e342241cf`): tes otomatis dari berkas OpenAPI, memeriksa status code, skema respons, dan properti API. Jalankan terhadap API contoh, bukan API produksi orang lain.
- Pact (`pact-foundation/pact`, MIT, 2196 stars, commit `b68abd9a0959`): tes kontrak consumer driven, konsumen menulis kontrak yang harus dipenuhi provider.
- Hoppscotch (`hoppscotch/hoppscotch`, MIT, 81103 stars, commit `f690151d3f26`) dan Bruno (`usebruno/bruno`, MIT, 48857 stars, commit `9c3f52428c13`): koleksi request manual untuk memeriksa tiap endpoint satu per satu dan menyimpan buktinya.

## 5. Laporkan hasil dengan jujur

Laporan tes berisi: jumlah tes, jumlah lolos, jumlah gagal, dan daftar tiap tes yang gagal beserta penyebabnya. Bila ada perilaku yang belum dites, tulis sebagai untested, bukan sebagai lolos. Bila spesifikasi berubah dan tes gagal, yang diperbaiki adalah implementasi atau spesifikasi, dan perubahan itu dicatat, bukan tesnya yang dilonggarkan diam diam.

## Contoh input ke output nyata

Input: spesifikasi `examples/bookstore-api/openapi.yaml` dan server `examples/bookstore-api/server.py`.

Output: 14 tes kontrak, semua lolos. Contoh tiga tes nyata dari hasil jalan di VM ini:

- `GET /books` mengembalikan 200 dengan 3 buku awal, field tiap buku lolos validasi skema.
- `POST /orders` dengan jumlah 999 untuk buku stok 5 mengembalikan 422 dan stok tetap 5.
- `POST /books` tanpa header auth mengembalikan 401.

Angka lengkap ada di `TESTED.md`. Schemathesis dan Pact belum dijalankan di VM ini dan ditulis sebagai untested.

## Yang tidak boleh dilakukan skill ini

- Menulis tes yang selalu lolos, misal tes tanpa assertion.
- Mengubah tes agar lolos tanpa memperbaiki implementasi atau spesifikasi.
- Mengaku perilaku sama dengan spesifikasi bila ada kontrak yang belum dites.
- Menjalankan tes kontrak terhadap API produksi orang lain.
