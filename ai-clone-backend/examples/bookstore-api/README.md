# API Toko Buku Contoh

Sistem contoh milik sendiri untuk repo ai-clone-backend. API toko buku kecil dengan 6 endpoint, skema SQLite, dan tes kontrak. Data fiktif, bukan layanan nyata. Token demo hanya untuk latihan lokal, bukan pola produksi.

## Berkas

| Berkas | Isi |
|---|---|
| `openapi.yaml` | Spesifikasi OpenAPI 3.1, 6 endpoint, 5 skema |
| `schema.sql` | Skema SQLite: tabel `books` dan `orders`, 3 indeks, 3 buku awal |
| `server.py` | Server contoh, pustaka standar Python saja, SQLite di memori |
| `contract-test.py` | Tes kontrak, 14 tes |

## Jalankan

```bash
python3 examples/bookstore-api/server.py &
python3 examples/bookstore-api/contract-test.py
```

Hasil di VM ini: 14 tes lolos, 0 gagal.

## Endpoint

| Method | Path | Auth | Sukses | Gagal |
|---|---|---|---|---|
| GET | /books | tidak | 200, daftar buku | 500 |
| GET | /books/{id} | tidak | 200, satu buku | 404 |
| POST | /books | token | 201, buku baru | 400, 401 |
| PUT | /books/{id} | token | 200, buku diubah | 400, 401, 404 |
| DELETE | /books/{id} | token | 204 | 401, 404 |
| POST | /orders | token | 201, order baru | 400, 401, 404, 422 |

## Aturan bisnis

- `POST /orders` menolak dengan 422 bila jumlah melebihi stok, dan stok tidak berubah.
- `POST /orders` yang sukses mengurangi stok buku sebesar jumlah yang dipesan, dalam satu transaksi.
- `POST /books` menolak dengan 400 bila harga negatif atau judul kosong.
- `GET /books` mendukung filter `author` dan paging `limit` dan `offset`.

## Hasil tes nyata

Tes kontrak di VM ini, 14 tes:

- `GET /books` mengembalikan 200 dengan 3 buku awal.
- `GET /books?author=Andrea Hirata` mengembalikan 1 buku, Laskar Pelangi.
- `GET /books?limit=1` mengembalikan 1 buku.
- `GET /books/1` mengembalikan Laut Bercerita.
- `GET /books/999999` mengembalikan 404.
- `POST /books` tanpa token mengembalikan 401, token salah juga 401.
- `POST /books` dengan token mengembalikan 201, buku baru ber-id 4.
- `POST /books` harga negatif dan judul kosong masing masing mengembalikan 400.
- `POST /orders` jumlah 2 untuk buku stok 5 mengembalikan 201 dengan total 198000 sen, stok jadi 3.
- `POST /orders` jumlah 999 mengembalikan 422 dan stok tetap 3.
- `POST /orders` buku tidak ada mengembalikan 404.
- `DELETE /books/4` mengembalikan 204, `GET` sesudahnya mengembalikan 404.

PUT dites manual di luar rangkaian tes kontrak: `PUT /books/2` dengan token mengembalikan 200 dan judul berubah jadi Bumi Manusia Revisi, tanpa token mengembalikan 401. PUT belum masuk ke `contract-test.py`, lihat `TESTED.md`.

## Batas contoh ini

- Auth memakai satu token demo hardcode. Jangan dipakai di sistem nyata.
- Queue email order hanya dirancang di skill `endpoint-auth-queue-design`, belum diimplementasikan.
- Server memakai SQLite di memori. Data hilang saat server dimatikan.
