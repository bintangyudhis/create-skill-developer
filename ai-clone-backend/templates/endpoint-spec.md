# Spesifikasi Endpoint

## Endpoint

- Method:
- Path:
- Auth: ya / tidak (tulis jenisnya bila ya)

## Deskripsi

- Satu kalimat: apa yang dilakukan endpoint ini.

## Request

- Header wajib:
- Query parameter:
- Path parameter:
- Body (tulis skema field, tipe, wajib atau opsional):

| Field | Tipe | Wajib | Aturan |
|---|---|---|---|
| | | | |

## Respons sukses

- Status:
- Body (tulis skema field dan tipe):

## Respons gagal

| Status | Kapan | Body |
|---|---|---|
| 400 | Input tidak valid | |
| 401 | Tanpa token atau token salah | |
| 404 | Data tidak ditemukan | |
| 422 | Aturan bisnis dilanggar | |

## Aturan bisnis

- Tulis tiap aturan yang dijalankan endpoint ini, beserta buktinya di tes kontrak.

## Efek samping

- Tulis perubahan database atau queue yang terjadi bila sukses, dan apa yang tidak berubah bila gagal.

## Contoh terisi sebagian

Contoh dari repo ini: `POST /orders` di API toko buku contoh. Auth token Bearer wajib. Body `book_id` dan `quantity` wajib. Sukses 201 dengan order baru. Gagal 401 tanpa token, 404 bila buku tidak ada, 422 bila jumlah melebihi stok. Efek samping: stok buku berkurang sebesar jumlah dalam satu transaksi. Lihat `examples/bookstore-api/openapi.yaml` dan `examples/bookstore-api/README.md`.
