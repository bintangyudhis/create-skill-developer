"""Klien API dengan retry dan kunci idempotensi.

Retry maksimal tiga kali dengan jeda 1, 2, lalu 4 detik, hanya untuk
status 429 dan 5xx. Tiap pembuatan order memakai satu kunci
idempotensi, jadi pengiriman ulang tidak membuat order ganda.

Pemakaian, dengan mock_server.py jalan di terminal lain:
  python3 client.py
  python3 client.py --api
"""

import argparse
import json
import sys
import time
import urllib.error
import urllib.request
import uuid

BASE_URL = "http://127.0.0.1:8765"
DELAYS = [1, 2, 4]


def post_order(item, total, key):
    payload = json.dumps({"item": item, "total": total}).encode("utf-8")
    for attempt, delay in enumerate(DELAYS, start=1):
        req = urllib.request.Request(
            f"{BASE_URL}/orders",
            data=payload,
            headers={"Content-Type": "application/json", "Idempotency-Key": key},
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=10) as resp:
                return resp.status, json.load(resp)
        except urllib.error.HTTPError as err:
            if err.code in (429, 500, 502, 503) and attempt < len(DELAYS):
                print(f"Percobaan {attempt} gagal ({err.code}), coba lagi setelah {delay} detik")
                time.sleep(delay)
                continue
            raise
    raise RuntimeError("retry habis")


def fetch_public_api():
    req = urllib.request.Request(
        "https://jsonplaceholder.typicode.com/posts/1",
        headers={"User-Agent": "ai-automation-latihan/1.0"},
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = json.load(resp)
    print(f"API publik: id={data['id']} judul={data['title'][:40]}")
    return data


def main(argv=None):
    parser = argparse.ArgumentParser(description="Klien API dengan retry dan idempotensi")
    parser.add_argument("--api", action="store_true", help="Panggil API publik JSONPlaceholder")
    args = parser.parse_args(argv)
    if args.api:
        fetch_public_api()
        return 0
    key = str(uuid.uuid4())
    status, first = post_order("Kopi Gayo", 45000, key)
    print(f"Order pertama: status={status} id={first['id']}")
    status2, second = post_order("Kopi Gayo", 45000, key)
    print(f"Order ulang kunci sama: status={status2} id={second['id']}")
    if first["id"] != second["id"]:
        print("GAGAL: order ganda dibuat")
        return 1
    print("Lolos: satu order untuk satu kunci idempotensi")
    return 0


if __name__ == "__main__":
    sys.exit(main())
