"""Server API demo untuk contoh API test.

Server HTTP standar library saja, tanpa dependensi luar. Jalankan
dengan: python3 server.py (port 8765). Dipakai oleh test_api.py
yang menyalakan server ini otomatis lewat fixture.
"""

import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PENGGUNA = {
    1: {"id": 1, "nama": "Bintang", "email": "bintang@contoh.id"},
    2: {"id": 2, "nama": "Aulky", "email": "aulky@contoh.id"},
}

TOKEN_VALID = "token-demo-123"


class Handler(BaseHTTPRequestHandler):
    def _kirim(self, status, isi):
        badan = json.dumps(isi).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(badan)))
        self.end_headers()
        self.wfile.write(badan)

    def _butuh_auth(self):
        return self.headers.get("Authorization") == "Bearer " + TOKEN_VALID

    def do_GET(self):
        if self.path == "/health":
            self._kirim(200, {"status": "ok"})
            return
        if self.path == "/pengguna":
            if not self._butuh_auth():
                self._kirim(401, {"error": "token tidak valid"})
                return
            self._kirim(200, list(PENGGUNA.values()))
            return
        if self.path.startswith("/pengguna/"):
            if not self._butuh_auth():
                self._kirim(401, {"error": "token tidak valid"})
                return
            try:
                uid = int(self.path.split("/")[2])
            except ValueError:
                self._kirim(400, {"error": "id harus angka"})
                return
            pengguna = PENGGUNA.get(uid)
            if pengguna is None:
                self._kirim(404, {"error": "pengguna tidak ditemukan"})
                return
            self._kirim(200, pengguna)
            return
        self._kirim(404, {"error": "rute tidak dikenal"})

    def do_POST(self):
        if self.path != "/pengguna":
            self._kirim(404, {"error": "rute tidak dikenal"})
            return
        if not self._butuh_auth():
            self._kirim(401, {"error": "token tidak valid"})
            return
        try:
            panjang = int(self.headers.get("Content-Length") or 0)
            isi = json.loads(self.rfile.read(panjang) or b"{}")
        except (ValueError, json.JSONDecodeError):
            self._kirim(400, {"error": "badan harus JSON valid"})
            return
        if not isi.get("nama") or not isi.get("email"):
            self._kirim(422, {"error": "nama dan email wajib diisi"})
            return
        if "@" not in isi["email"]:
            self._kirim(422, {"error": "email tidak valid"})
            return
        baru_id = max(PENGGUNA) + 1
        PENGGUNA[baru_id] = {"id": baru_id, "nama": isi["nama"], "email": isi["email"]}
        self._kirim(201, PENGGUNA[baru_id])

    def log_message(self, format, *args):
        pass


if __name__ == "__main__":
    server = ThreadingHTTPServer(("127.0.0.1", 8765), Handler)
    print("Server demo jalan di http://127.0.0.1:8765")
    server.serve_forever()
