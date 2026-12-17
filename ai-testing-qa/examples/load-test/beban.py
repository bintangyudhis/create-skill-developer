"""Uji beban ringan dengan Python standar library saja.

Menembak endpoint /health server demo (server.py) dari beberapa
utas sekaligus, lalu melaporkan latensi dan tingkat error. Ini
bukan pengganti k6 untuk beban besar, tapi cukup untuk membuktikan
server demo tahan 100 request paralel tanpa error.

Jalankan server dulu di terminal lain: python3 ../api-test/server.py
Lalu: python3 beban.py
"""

import concurrent.futures
import statistics
import time
import urllib.request

URL = "http://127.0.0.1:8765/health"
TOTAL = 100
PARALEL = 10


def satu_request(_):
    mulai = time.perf_counter()
    try:
        with urllib.request.urlopen(URL, timeout=5) as r:
            r.read()
            return (time.perf_counter() - mulai) * 1000, r.status
    except Exception:
        return (time.perf_counter() - mulai) * 1000, 0


def main():
    mulai = time.perf_counter()
    with concurrent.futures.ThreadPoolExecutor(max_workers=PARALEL) as pool:
        hasil = list(pool.map(satu_request, range(TOTAL)))
    total_waktu = time.perf_counter() - mulai
    latensi = sorted(ms for ms, _ in hasil)
    sukses = sum(1 for _, s in hasil if s == 200)
    print(f"Total request: {TOTAL}")
    print(f"Paralel: {PARALEL}")
    print(f"Waktu total: {total_waktu:.2f} detik")
    print(f"Request per detik: {TOTAL / total_waktu:.1f}")
    print(f"Sukses (200): {sukses}")
    print(f"Gagal: {TOTAL - sukses}")
    print(f"Latensi median: {statistics.median(latensi):.1f} ms")
    print(f"Latensi p95: {latensi[int(len(latensi) * 0.95) - 1]:.1f} ms")
    print(f"Latensi maks: {latensi[-1]:.1f} ms")


if __name__ == "__main__":
    main()
