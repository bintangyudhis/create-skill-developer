#!/usr/bin/env python3
"""Tes kontrak API toko buku contoh.

Menyalakan server contoh di port 8766, menjalankan 14 tes terhadap
spesifikasi examples/bookstore-api/openapi.yaml, lalu mematikan server.
Tiap tes memeriksa status code, struktur body lewat jsonschema, dan
efek samping di database bila relevan.

Jalankan dari root repo: python3 examples/bookstore-api/contract-test.py
"""

import json
import subprocess
import sys
import time
import urllib.request
import urllib.error
from pathlib import Path

import yaml
from jsonschema import validate

ROOT = Path(__file__).resolve().parent
BASE = "http://127.0.0.1:8766"
TOKEN = "demo-token-123"

with open(ROOT / "openapi.yaml", encoding="utf-8") as f:
    SPEC = yaml.safe_load(f)

BOOK_SCHEMA = SPEC["components"]["schemas"]["Book"]
ORDER_SCHEMA = SPEC["components"]["schemas"]["Order"]
ERROR_SCHEMA = SPEC["components"]["schemas"]["Error"]

RESULTS = []


def check(name, ok, detail=""):
    RESULTS.append((name, ok, detail))
    print(("LOLOS " if ok else "GAGAL ") + name + ((" - " + detail) if detail else ""))


def request(method, path, body=None, token=None):
    data = json.dumps(body).encode("utf-8") if body is not None else None
    req = urllib.request.Request(BASE + path, data=data, method=method)
    req.add_header("Content-Type", "application/json")
    if token:
        req.add_header("Authorization", "Bearer " + token)
    try:
        with urllib.request.urlopen(req, timeout=5) as resp:
            raw = resp.read().decode("utf-8")
            return resp.status, json.loads(raw) if raw else None
    except urllib.error.HTTPError as e:
        raw = e.read().decode("utf-8")
        return e.code, json.loads(raw) if raw else None


def main():
    server = subprocess.Popen(
        [sys.executable, str(ROOT / "server.py"), "8766"],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    try:
        for _ in range(50):
            try:
                status, _ = request("GET", "/books")
                if status == 200:
                    break
            except Exception:
                time.sleep(0.1)
        else:
            print("server contoh tidak mau jalan")
            return 1

        status, books = request("GET", "/books")
        ok = status == 200 and isinstance(books, list) and len(books) == 3
        if ok:
            for book in books:
                validate(book, BOOK_SCHEMA)
        check("GET /books kembalikan 200 dengan 3 buku awal", ok, f"status={status} jumlah={len(books) if isinstance(books, list) else '?'}")

        status, books = request("GET", "/books?author=Andrea%20Hirata")
        ok = status == 200 and len(books) == 1 and books[0]["title"] == "Laskar Pelangi"
        check("GET /books?author filter satu buku", ok, f"status={status} jumlah={len(books) if isinstance(books, list) else '?'}")

        status, books = request("GET", "/books?limit=1")
        ok = status == 200 and len(books) == 1
        check("GET /books?limit=1 kembalikan 1 buku", ok, f"status={status}")

        status, book = request("GET", "/books/1")
        ok = status == 200
        if ok:
            validate(book, BOOK_SCHEMA)
            ok = book["title"] == "Laut Bercerita"
        check("GET /books/1 kembalikan buku yang benar", ok, f"status={status}")

        status, body = request("GET", "/books/999999")
        ok = status == 404
        if ok:
            validate(body, ERROR_SCHEMA)
        check("GET /books/999999 kembalikan 404", ok, f"status={status}")

        status, body = request("POST", "/books", {"title": "X", "author": "Y", "price_cents": 1000, "stock": 1})
        ok = status == 401
        if ok:
            validate(body, ERROR_SCHEMA)
        check("POST /books tanpa token kembalikan 401", ok, f"status={status}")

        status, body = request("POST", "/books", {"title": "X", "author": "Y", "price_cents": 1000, "stock": 1}, token="salah")
        ok = status == 401
        check("POST /books token salah kembalikan 401", ok, f"status={status}")

        status, book = request("POST", "/books", {"title": "Buku Baru", "author": "Penulis Baru", "price_cents": 50000, "stock": 10}, token=TOKEN)
        ok = status == 201
        if ok:
            validate(book, BOOK_SCHEMA)
            ok = book["title"] == "Buku Baru" and book["id"] == 4
        new_id = book["id"] if isinstance(book, dict) and "id" in book else None
        check("POST /books dengan token kembalikan 201", ok, f"status={status} id={new_id}")

        status, body = request("POST", "/books", {"title": "X", "author": "Y", "price_cents": -1, "stock": 1}, token=TOKEN)
        ok = status == 400
        check("POST /books harga negatif kembalikan 400", ok, f"status={status}")

        status, body = request("POST", "/books", {"title": "", "author": "Y", "price_cents": 1000, "stock": 1}, token=TOKEN)
        ok = status == 400
        check("POST /books judul kosong kembalikan 400", ok, f"status={status}")

        _, before = request("GET", "/books/1")
        stock_before = before["stock"]
        status, order = request("POST", "/orders", {"book_id": 1, "quantity": 2}, token=TOKEN)
        ok = status == 201
        if ok:
            validate(order, ORDER_SCHEMA)
            ok = order["total_cents"] == 99000 * 2
        _, after = request("GET", "/books/1")
        ok = ok and after["stock"] == stock_before - 2
        check("POST /orders sukses kurangi stok sebesar jumlah", ok, f"status={status} stok {stock_before} jadi {after['stock']}")

        _, before = request("GET", "/books/1")
        stock_before = before["stock"]
        status, body = request("POST", "/orders", {"book_id": 1, "quantity": 999}, token=TOKEN)
        _, after = request("GET", "/books/1")
        ok = status == 422 and after["stock"] == stock_before
        check("POST /orders stok kurang kembalikan 422 dan stok tetap", ok, f"status={status} stok={after['stock']}")

        status, body = request("POST", "/orders", {"book_id": 999999, "quantity": 1}, token=TOKEN)
        ok = status == 404
        check("POST /orders buku tidak ada kembalikan 404", ok, f"status={status}")

        status, _ = request("DELETE", f"/books/{new_id}", token=TOKEN)
        status_get, _ = request("GET", f"/books/{new_id}")
        ok = status == 204 and status_get == 404
        check("DELETE /books hapus buku lalu GET kembalikan 404", ok, f"delete={status} get={status_get}")

        passed = sum(1 for _, ok, _ in RESULTS if ok)
        print(f"\n{passed}/{len(RESULTS)} tes lolos")
        return 0 if passed == len(RESULTS) else 1
    finally:
        server.terminate()
        server.wait(timeout=5)


if __name__ == "__main__":
    sys.exit(main())
