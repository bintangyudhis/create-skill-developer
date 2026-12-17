-- Skema API toko buku contoh, milik sendiri. Dijalankan ke SQLite.
-- Uang disimpan sebagai integer sen agar tidak ada galat pembulatan.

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

CREATE INDEX idx_orders_book_id ON orders(book_id);
CREATE INDEX idx_orders_user_id ON orders(user_id);
CREATE INDEX idx_books_author ON books(author);

-- Data awal fiktif, 3 buku.
INSERT INTO books (title, author, price_cents, stock, created_at) VALUES
  ('Laut Bercerita', 'Leila S. Chudori', 99000, 5, '2026-12-13T00:00:00Z'),
  ('Bumi Manusia', 'Pramoedya Ananta Toer', 89000, 3, '2026-12-13T00:00:00Z'),
  ('Laskar Pelangi', 'Andrea Hirata', 79000, 8, '2026-12-13T00:00:00Z');
