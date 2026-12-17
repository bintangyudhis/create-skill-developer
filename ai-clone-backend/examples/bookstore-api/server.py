#!/usr/bin/env python3
"""Server contoh API toko buku, milik sendiri.

Pustaka standar Python saja, SQLite di memori. Token demo hanya untuk
latihan lokal, bukan pola produksi. Jalankan: python3 server.py [port]
"""

import json
import sqlite3
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs

DEMO_TOKEN = "demo-token-123"
SCHEMA_PATH = __file__.rsplit("/", 1)[0] + "/schema.sql"


def build_db():
    conn = sqlite3.connect(":memory:", check_same_thread=False)
    conn.row_factory = sqlite3.Row
    with open(SCHEMA_PATH, encoding="utf-8") as f:
        conn.executescript(f.read())
    conn.commit()
    return conn


DB = build_db()


def book_row(row):
    return {
        "id": row["id"],
        "title": row["title"],
        "author": row["author"],
        "price_cents": row["price_cents"],
        "stock": row["stock"],
    }


def order_row(row):
    return {
        "id": row["id"],
        "book_id": row["book_id"],
        "quantity": row["quantity"],
        "total_cents": row["total_cents"],
        "status": row["status"],
    }


class Handler(BaseHTTPRequestHandler):
    def log_message(self, fmt, *args):
        pass

    def send_json(self, status, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def send_error_json(self, status, message):
        self.send_json(status, {"error": message})

    def read_body(self):
        length = int(self.headers.get("Content-Length") or 0)
        if length == 0:
            return {}
        try:
            return json.loads(self.rfile.read(length).decode("utf-8"))
        except (ValueError, UnicodeDecodeError):
            return None

    def authorized(self):
        auth = self.headers.get("Authorization") or ""
        return auth == "Bearer " + DEMO_TOKEN

    def do_GET(self):
        parsed = urlparse(self.path)
        query = parse_qs(parsed.query)
        if parsed.path == "/books":
            author = (query.get("author") or [None])[0]
            limit = int((query.get("limit") or ["20"])[0])
            offset = int((query.get("offset") or ["0"])[0])
            sql = "SELECT * FROM books"
            params = []
            if author:
                sql += " WHERE author = ?"
                params.append(author)
            sql += " ORDER BY id LIMIT ? OFFSET ?"
            params.extend([limit, offset])
            rows = DB.execute(sql, params).fetchall()
            self.send_json(200, [book_row(r) for r in rows])
            return
        if parsed.path.startswith("/books/"):
            book_id = parsed.path.split("/")[2]
            row = DB.execute("SELECT * FROM books WHERE id = ?", (book_id,)).fetchone()
            if row is None:
                self.send_error_json(404, "book not found")
                return
            self.send_json(200, book_row(row))
            return
        self.send_error_json(404, "not found")

    def do_POST(self):
        parsed = urlparse(self.path)
        if parsed.path == "/books":
            if not self.authorized():
                self.send_error_json(401, "unauthorized")
                return
            body = self.read_body()
            if body is None:
                self.send_error_json(400, "invalid json")
                return
            error = self.validate_book(body)
            if error:
                self.send_error_json(400, error)
                return
            cur = DB.execute(
                "INSERT INTO books (title, author, price_cents, stock, created_at)"
                " VALUES (?, ?, ?, ?, '2026-12-13T00:00:00Z')",
                (body["title"], body["author"], body["price_cents"], body["stock"]),
            )
            DB.commit()
            row = DB.execute("SELECT * FROM books WHERE id = ?", (cur.lastrowid,)).fetchone()
            self.send_json(201, book_row(row))
            return
        if parsed.path == "/orders":
            if not self.authorized():
                self.send_error_json(401, "unauthorized")
                return
            body = self.read_body()
            if body is None:
                self.send_error_json(400, "invalid json")
                return
            book_id = body.get("book_id")
            quantity = body.get("quantity")
            if not isinstance(book_id, int) or not isinstance(quantity, int) or quantity < 1:
                self.send_error_json(400, "book_id and quantity must be valid")
                return
            book = DB.execute("SELECT * FROM books WHERE id = ?", (book_id,)).fetchone()
            if book is None:
                self.send_error_json(404, "book not found")
                return
            if book["stock"] < quantity:
                self.send_error_json(422, "insufficient stock")
                return
            total = book["price_cents"] * quantity
            DB.execute(
                "UPDATE books SET stock = stock - ? WHERE id = ?", (quantity, book_id)
            )
            cur = DB.execute(
                "INSERT INTO orders (book_id, user_id, quantity, total_cents, status, created_at)"
                " VALUES (?, 1, ?, ?, 'created', '2026-12-13T00:00:00Z')",
                (book_id, quantity, total),
            )
            DB.commit()
            row = DB.execute("SELECT * FROM orders WHERE id = ?", (cur.lastrowid,)).fetchone()
            self.send_json(201, order_row(row))
            return
        self.send_error_json(404, "not found")

    def do_PUT(self):
        parsed = urlparse(self.path)
        if not parsed.path.startswith("/books/"):
            self.send_error_json(404, "not found")
            return
        if not self.authorized():
            self.send_error_json(401, "unauthorized")
            return
        body = self.read_body()
        if body is None:
            self.send_error_json(400, "invalid json")
            return
        error = self.validate_book(body)
        if error:
            self.send_error_json(400, error)
            return
        book_id = parsed.path.split("/")[2]
        row = DB.execute("SELECT * FROM books WHERE id = ?", (book_id,)).fetchone()
        if row is None:
            self.send_error_json(404, "book not found")
            return
        DB.execute(
            "UPDATE books SET title = ?, author = ?, price_cents = ?, stock = ? WHERE id = ?",
            (body["title"], body["author"], body["price_cents"], body["stock"], book_id),
        )
        DB.commit()
        row = DB.execute("SELECT * FROM books WHERE id = ?", (book_id,)).fetchone()
        self.send_json(200, book_row(row))

    def do_DELETE(self):
        parsed = urlparse(self.path)
        if not parsed.path.startswith("/books/"):
            self.send_error_json(404, "not found")
            return
        if not self.authorized():
            self.send_error_json(401, "unauthorized")
            return
        book_id = parsed.path.split("/")[2]
        row = DB.execute("SELECT * FROM books WHERE id = ?", (book_id,)).fetchone()
        if row is None:
            self.send_error_json(404, "book not found")
            return
        DB.execute("DELETE FROM books WHERE id = ?", (book_id,))
        DB.commit()
        self.send_response(204)
        self.send_header("Content-Length", "0")
        self.end_headers()

    def validate_book(self, body):
        title = body.get("title")
        author = body.get("author")
        price = body.get("price_cents")
        stock = body.get("stock")
        if not isinstance(title, str) or not title.strip():
            return "title must be a non-empty string"
        if not isinstance(author, str) or not author.strip():
            return "author must be a non-empty string"
        if not isinstance(price, int) or isinstance(price, bool) or price < 0:
            return "price_cents must be a non-negative integer"
        if not isinstance(stock, int) or isinstance(stock, bool) or stock < 0:
            return "stock must be a non-negative integer"
        return None


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8765
    server = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    print(f"server contoh jalan di http://127.0.0.1:{port}", flush=True)
    server.serve_forever()
