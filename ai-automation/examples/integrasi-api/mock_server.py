"""Server tiruan untuk tes integrasi API.

Sengaja gagal sekali (500) lalu berhasil, dan menolak membuat order
ganda untuk kunci idempotensi yang sama. Hanya untuk tes lokal.

Jalankan di terminal pertama:
  python3 mock_server.py

Lalu di terminal kedua:
  python3 client.py
"""

import json
from http.server import BaseHTTPRequestHandler, HTTPServer

ORDERS = {}
FAIL_ONCE = {"done": False}


class Handler(BaseHTTPRequestHandler):
    def _send(self, code, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        if self.path != "/orders":
            self._send(404, {"error": "tidak ditemukan"})
            return
        if not FAIL_ONCE["done"]:
            FAIL_ONCE["done"] = True
            self._send(500, {"error": "gagal sementara, coba lagi"})
            return
        key = self.headers.get("Idempotency-Key", "")
        if not key:
            self._send(400, {"error": "Idempotency-Key wajib diisi"})
            return
        length = int(self.headers.get("Content-Length", "0"))
        data = json.loads(self.rfile.read(length) or b"{}")
        if key in ORDERS:
            self._send(200, ORDERS[key])
            return
        order = {"id": len(ORDERS) + 1, "item": data.get("item"), "total": data.get("total")}
        ORDERS[key] = order
        self._send(201, order)

    def log_message(self, fmt, *args):
        pass


if __name__ == "__main__":
    HTTPServer(("127.0.0.1", 8765), Handler).serve_forever()
