# Hasil Tes

Tes dijalankan di VM ini pada 2026-12-13 dengan Python 3.12.3, PyYAML 6.0.1, jsonschema, SQLite 3, dan Node 24.22.1. Semua angka di bawah adalah hasil nyata, bukan perkiraan.

## Validasi struktur OpenAPI

Perintah:

```bash
python3 examples/scripts/validate-openapi.py examples/bookstore-api/openapi.yaml
```

Hasil: versi OpenAPI 3.1.0, 6 endpoint, 5 skema, 0 kesalahan struktur.

## Skema database

Perintah:

```bash
sqlite3 /tmp/bookstore-test.db < examples/bookstore-api/schema.sql
sqlite3 /tmp/bookstore-test.db "SELECT COUNT(*) FROM books;"
```

Hasil: skema terbentuk tanpa galat, 3 buku awal masuk, 3 indeks terbentuk. Isi awal: Laut Bercerita stok 5, Bumi Manusia stok 3, Laskar Pelangi stok 8.

## Tes kontrak

Perintah:

```bash
python3 examples/bookstore-api/contract-test.py
```

Hasil: 14 tes lolos, 0 gagal. Rincian tiap tes:

- `GET /books` 200 dengan 3 buku awal.
- `GET /books?author=Andrea Hirata` 200 dengan 1 buku.
- `GET /books?limit=1` 200 dengan 1 buku.
- `GET /books/1` 200, judul Laut Bercerita.
- `GET /books/999999` 404.
- `POST /books` tanpa token 401, token salah 401.
- `POST /books` dengan token 201, buku baru ber-id 4.
- `POST /books` harga negatif 400, judul kosong 400.
- `POST /orders` jumlah 2 untuk buku stok 5: 201, total 198000 sen, stok jadi 3.
- `POST /orders` jumlah 999: 422 dan stok tetap 3.
- `POST /orders` buku tidak ada 404.
- `DELETE /books/4` 204, `GET` sesudahnya 404.

Struktur tiap respons sukses dan tiap respons galat diperiksa dengan `jsonschema` terhadap skema di `openapi.yaml`.

## PUT dites manual

Perintah:

```bash
python3 examples/bookstore-api/server.py 8767 &
curl -X PUT -H "Authorization: Bearer demo-token-123" -d '{"title":"Bumi Manusia Revisi","author":"Pramoedya Ananta Toer","price_cents":90000,"stock":4}' http://127.0.0.1:8767/books/2
```

Hasil: `PUT /books/2` dengan token mengembalikan 200 dan judul berubah jadi Bumi Manusia Revisi, harga 90000, stok 4. Tanpa token mengembalikan 401. PUT belum masuk ke `contract-test.py`, jadi belum dihitung dalam 14 tes di atas.

## Token demo

Token `demo-token-123` di server contoh adalah placeholder hardcode untuk latihan lokal saja. Bukan secret nyata dan tidak terhubung ke layanan apa pun. Skill `endpoint-auth-queue-design` menjelaskan pola produksi yang benar: token acak per pengguna, disimpan sebagai hash, dengan masa berlaku dan pencabutan.

## Tes yang belum dijalankan (untested)

- FastAPI, Express, dan NestJS: belum dipasang atau dijalankan di VM ini. Perintah di skill memakai sintaks dari dokumentasi resmi tiap framework.
- Prisma, Drizzle ORM, dan TypeORM: belum dipasang atau dijalankan di VM ini. Skema contoh dites dengan SQLite langsung, bukan lewat ORM.
- Swagger UI dan OpenAPI Generator: belum dijalankan di VM ini.
- Hoppscotch dan Bruno: belum dipasang atau dijalankan di VM ini.
- Schemathesis dan Pact: belum dipasang atau dijalankan di VM ini. Tes kontrak di repo ini memakai skrip Python sendiri dengan `jsonschema`.
- BullMQ: belum dipasang atau dijalankan di VM ini, butuh Redis. Queue email order hanya dirancang di dokumen, belum diimplementasikan di server contoh.
- Ajv: belum dijalankan di VM ini. Validasi JSON Schema di repo ini memakai `jsonschema` Python yang teruji jalan.
- Supabase MCP: butuh token Supabase, tidak ada di VM ini. Perintah `claude mcp add` juga untested.
- PUT belum masuk ke rangkaian tes kontrak otomatis, baru dites manual seperti di atas.
