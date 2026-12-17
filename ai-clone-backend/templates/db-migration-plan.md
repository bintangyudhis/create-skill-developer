# Rencana Migrasi Database

## Perubahan

- Nomor migrasi:
- Tanggal:
- Ringkasan satu kalimat:

## Alasan

- Tulis perilaku fitur yang butuh perubahan ini. Tanpa alasan fitur, migrasi tidak jalan.

## SQL naik

```sql
-- Tulis perintah SQL yang mengubah skema ke versi baru.
```

## SQL turun

```sql
-- Tulis perintah SQL yang mengembalikan skema ke versi lama.
-- Bila tidak bisa turun tanpa kehilangan data, tulis itu apa adanya.
```

## Data lama yang terdampak

- Tabel yang berubah:
- Jumlah baris yang terdampak:
- Skrip backfill:
- Cara memeriksa hasil backfill:

## Indeks baru

| Indeks | Tabel | Kolom | Query yang memakainya |
|---|---|---|---|
| | | | |

Bila tidak ada indeks baru, tulis "tidak ada".

## Risiko dan rollback

- Risiko terbesar:
- Cara rollback:
- Waktu henti yang dibutuhkan: ya / tidak (tulis alasannya)

## Tes

- Perintah tes migrasi:
- Hasil tes: (tulis angka nyata, misal migrasi naik dan turun lolos di database salinan)

## Contoh terisi sebagian

Contoh dari repo ini: skema awal API toko buku contoh di `examples/bookstore-api/schema.sql` membuat tabel `books` dan `orders` beserta tiga indeks. Migrasi dites dengan menjalankan berkas skema ke database SQLite kosong, lalu menjalankan tes kontrak 14 tes dan semuanya lolos. Lihat `TESTED.md`.
