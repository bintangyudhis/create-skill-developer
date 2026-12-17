"""Lab lokal untuk latihan pentest, hanya di 127.0.0.1.

Jalankan: python3 lab.py
Buka: http://127.0.0.1:8765/

Lab ini SENGAJA rentan untuk latihan di mesin sendiri. Jangan
menjalankannya di server yang bisa diakses orang lain, dan jangan
menyalin pola rentan di sini ke aplikasi nyata.

Endpoint latihan:
- /            halaman utama, daftar endpoint
- /search?q=   reflected XSS latihan, input ditampilkan mentah
- /user?id=    IDOR latihan, profil pengguna 1 sampai 3
- /fetch?url=  SSRF latihan, hanya boleh ke 127.0.0.1:8765
- /login       form login latihan, kredensial demo di halaman

Semua data di sini fiktif. Tidak ada data nyata.
"""

import html
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

USERS = {
    "1": {"nama": "Andi (akun demo)", "email": "andi@lab.local", "saldo": 100000},
    "2": {"nama": "Budi (pengguna lain)", "email": "budi@lab.local", "saldo": 250000},
    "3": {"nama": "Citra (pengguna lain)", "email": "citra@lab.local", "saldo": 50000},
}

LOGIN_DEMO = {"username": "demo", "password": "demo1234"}


class Handler(BaseHTTPRequestHandler):
    def _kirim(self, isi, kode=200):
        data = isi.encode()
        self.send_response(kode)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        u = urlparse(self.path)
        q = parse_qs(u.query)
        if u.path == "/":
            self._kirim(
                "<h1>Lab Pentest Lokal</h1>"
                "<p>Lab latihan di mesin sendiri. Lihat SCOPE-AND-ETHICS.md.</p>"
                "<ul>"
                "<li><a href='/search?q=test'>/search?q=test</a> latihan XSS</li>"
                "<li><a href='/user?id=1'>/user?id=1</a> latihan IDOR</li>"
                "<li><a href='/fetch?url=http://127.0.0.1:8765/'>/fetch?url=...</a> latihan SSRF</li>"
                "<li><a href='/login'>/login</a> latihan auth, demo/demo1234</li>"
                "</ul>"
            )
        elif u.path == "/search":
            # SENGAJA rentan: input ditampilkan mentah tanpa escape.
            nilai = q.get("q", [""])[0]
            self._kirim(f"<h1>Hasil cari: {nilai}</h1><p><a href='/'>Kembali</a></p>")
        elif u.path == "/user":
            uid = q.get("id", ["1"])[0]
            user = USERS.get(uid)
            if not user:
                self._kirim("<h1>Pengguna tidak ada</h1>", 404)
                return
            self._kirim(
                f"<h1>{html.escape(user['nama'])}</h1>"
                f"<p>Email: {html.escape(user['email'])}</p>"
                f"<p>Saldo: Rp{user['saldo']}</p>"
            )
        elif u.path == "/fetch":
            target = q.get("url", [""])[0]
            # Batas lab: hanya ke server lab sendiri.
            if not target.startswith("http://127.0.0.1:8765/"):
                self._kirim("<h1>Ditolak: lab ini hanya boleh fetch ke 127.0.0.1:8765</h1>", 400)
                return
            try:
                with urllib.request.urlopen(target, timeout=5) as r:
                    isi = r.read(500).decode("utf-8", "replace")
                self._kirim(f"<h1>Hasil fetch</h1><pre>{html.escape(isi)}</pre>")
            except Exception as e:  # noqa: BLE001, lab lokal
                self._kirim(f"<h1>Fetch gagal: {html.escape(str(e))}</h1>", 502)
        elif u.path == "/login":
            self._kirim(
                "<h1>Login demo</h1>"
                "<p>Akun demo: demo / demo1234</p>"
                "<form method='post' action='/login'>"
                "Username: <input name='username'><br>"
                "Password: <input type='password' name='password'><br>"
                "<button type='submit'>Masuk</button></form>"
            )
        else:
            self._kirim("<h1>Tidak ada</h1>", 404)

    def do_POST(self):
        if urlparse(self.path).path != "/login":
            self._kirim("<h1>Tidak ada</h1>", 404)
            return
        panjang = int(self.headers.get("Content-Length", 0))
        data = parse_qs(self.rfile.read(panjang).decode())
        user = data.get("username", [""])[0]
        sandi = data.get("password", [""])[0]
        if user == LOGIN_DEMO["username"] and sandi == LOGIN_DEMO["password"]:
            self._kirim("<h1>Login berhasil</h1><p>Selamat datang, demo.</p>")
        else:
            self._kirim("<h1>Login gagal</h1><p><a href='/login'>Coba lagi</a></p>", 401)

    def log_message(self, fmt, *args):
        pass


if __name__ == "__main__":
    ThreadingHTTPServer(("127.0.0.1", 8765), Handler).serve_forever()
