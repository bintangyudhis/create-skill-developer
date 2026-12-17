---
name: database-schema-design
description: "Rancang skema database dari perilaku fitur yang diamati: tabel, relasi, indeks, dan migrasi. Pakai saat spesifikasi endpoint sudah ada dan pengguna minta dirancang skema databasenya, atau saat perilaku fitur menunjukkan data apa yang harus disimpan. Hanya untuk sistem milik sendiri atau sistem contoh. Jangan pakai untuk menyalin skema database pihak lain."
---

# Rancang Skema Database dari Perilaku Fitur

## Batas etika

Skill ini merancang skema baru dari perilaku fitur yang diamati secara sah. Jangan menyalin skema database pihak lain, jangan mengimpor data curian, dan jangan memakai dump database yang bukan milik sendiri. Lihat `SCOPE-AND-ETHICS.md` di repo ai-clone-backend.

## 1. Daftar entitas dari perilaku

Baca spesifikasi endpoint dan aturan bisnis, lalu tulis entitas yang harus disimpan. Satu entitas per kata benda yang punya siklus hidup sendiri.

Contoh dari API toko buku di repo ini:

- Buku: dibuat, dibaca, diubah, dihapus. Punya stok yang berubah saat order.
- Order: dibuat dari satu buku dan satu jumlah. Punya status dan total harga.
- Pengguna: pemilik token auth. Order selalu terikat ke pengguna.

Bila sebuah kata benda hanya muncul sebagai field di respons dan tidak pernah dibuat atau diubah sendiri, kemungkinan itu bukan tabel, melainkan field atau hasil hitung.

## 2. Tulis kolom dan tipe

Untuk tiap entitas, tulis kolom, tipe, dan aturan null. Pakai tipe yang paling sempit yang masih benar.

Contoh skema dari `examples/bookstore-api/schema.sql`:

```sql
CREATE TABLE books (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  title TEXT NOT NULL,
  author TEXT NOT NULL,
  price_cents INTEGER NOT NULL CHECK (price_cents >= 0),
  stock INTEGER NOT NULL DEFAULT 0 CHECK (stock >= 0),
  created_at TEXT NOT NULL
);

CREATE TABLE orders (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  book_id INTEGER NOT NULL REFERENCES books(id),
  user_id INTEGER NOT NULL,
  quantity INTEGER NOT NULL CHECK (quantity > 0),
  total_cents INTEGER NOT NULL CHECK (total_cents >= 0),
  status TEXT NOT NULL DEFAULT 'created',
  created_at TEXT NOT NULL
);
```

Aturan yang dipakai di contoh ini:

- Uang disimpan sebagai integer sen, bukan float, agar tidak ada galat pembulatan.
- `CHECK` dipakai untuk aturan yang tidak boleh dilanggar di level apa pun: harga tidak negatif, stok tidak negatif, jumlah order di atas nol.
- `status` punya nilai default dan daftar nilai yang diizinkan ditulis di spesifikasi, bukan hanya di kode.

## 3. Tentukan relasi dan indeks

Tulis relasi antar tabel dan alasan tiap indeks. Indeks hanya dibuat untuk kolom yang dipakai di filter, join, atau sort yang sering.

Contoh dari skema di atas:

- `orders.book_id` merujuk ke `books.id`. Order tanpa buku tidak boleh ada.
- Indeks di `orders(book_id)` untuk daftar order per buku.
- Indeks di `orders(user_id)` untuk daftar order per pengguna.
- Indeks di `books(author)` untuk filter `GET /books?author=`.

Bila indeks tidak punya query yang memakainya, jangan dibuat. Tulis query pemakainya di rencana migrasi.

## 4. Tulis rencana migrasi

Tulis rencana migrasi di `templates/db-migration-plan.md` sebelum mengubah skema. Rencana berisi: perubahan, alasan, perintah SQL naik, perintah SQL turun, data lama yang terdampak, dan cara rollback.

Aturan migrasi:

- Migrasi tidak menghapus kolom atau tabel dalam satu langkah. Tandai deprecated dulu, hapus di migrasi berikut setelah kode tidak memakainya lagi.
- Perubahan yang mengubah data lama wajib punya skrip backfill dan jumlah baris yang terdampak.
- Migrasi dites di salinan database dulu, bukan langsung di database yang dipakai.

## 5. Periksa dengan alat

Tool open source yang terverifikasi di `CURATION.md`:

- Prisma (`prisma/prisma`, Apache-2.0, 47822 stars, commit `b157b8791eaa`): ORM dan sistem migrasi untuk PostgreSQL, MySQL, dan SQLite. Skema ditulis deklaratif, migrasi dihasilkan dari perubahan skema.
- Drizzle ORM (`drizzle-team/drizzle-orm`, Apache-2.0, 36590 stars, commit `3bcb6a27ec1f`): ORM TypeScript dengan skema sebagai kode dan migrasi SQL biasa.
- TypeORM (`typeorm/typeorm`, MIT, 36699 stars, commit `a68efbacdfce`): ORM TypeScript dengan entity dan migrasi.
- Supabase MCP (`supabase-community/supabase-mcp`, Apache-2.0, 3055 stars, commit `85d9d8601d7c`): kelola proyek dan skema Postgres lewat MCP. Konfigurasi ada di `mcp/supabase-mcp.md`.

Skema contoh repo ini dites nyata dengan SQLite: `examples/bookstore-api/schema.sql` dijalankan ke database kosong dan semua tabel serta indeks terbentuk, lihat `TESTED.md`.

## Contoh input ke output nyata

Input: spesifikasi endpoint API toko buku di `examples/bookstore-api/openapi.yaml` dan aturan bisnis empat butir dari skill `api-behavior-analysis`.

Output: dua tabel `books` dan `orders` beserta tiga indeks, lengkap dengan `CHECK` dan relasi, di `examples/bookstore-api/schema.sql`. Server contoh memakai skema ini dan tes kontrak membuktikan stok berkurang dengan benar saat order dibuat dan order gagal dengan 422 saat stok kurang.

## Yang tidak boleh dilakukan skill ini

- Menambah kolom atau tabel yang tidak ada perilaku yang memakainya.
- Menyimpan kata sandi sebagai teks biasa. Kata sandi hanya disimpan sebagai hash.
- Menyimpan data pribadi yang tidak dibutuhkan fitur.
- Mengubah skema tanpa rencana migrasi dan tanpa cara rollback.
