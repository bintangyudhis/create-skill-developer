"""Lab lokal untuk latihan bug bounty, hanya di 127.0.0.1.

Jalankan: python3 lab.py
Buka: http://127.0.0.1:8766/

Lab ini SENGAJA rentan untuk latihan di mesin sendiri. Jangan
menjalankannya di server yang bisa diakses orang lain, dan jangan
menyalin pola rentan di sini ke aplikasi nyata.

Endpoint latihan:
- /            halaman utama, daftar endpoint
- /search?q=   reflected XSS latihan, input ditampilkan mentah
- /user?id=    IDOR latihan, profil pengguna 1 sampai 3
- /fetch?url=  SSRF latihan, hanya boleh ke 127.0.0.1:8766
- /login       form login latihan, kredensial demo di halaman
- /admin       panel admin latihan, cek cookie role
- /dashboard   halaman sesudah login, cek cookie session

Semua data di sini fiktif. Tidak ada data nyata.
"""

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
    def _kirim(self, isi, kode=200, header_tambahan=None):
        data = isi.encode()
        self.send_response(kode)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        if header_tambahan:
            for kunci, nilai in header_tambahan.items():
                self.send_header(kunci, nilai)
        self.end_headers()
        self.wfile.write(data)

    def _cookie(self, nama):
        mentah = self.headers.get("Cookie", "")
        for bagian in mentah.split(";"):
            bagian = bagian.strip()
            if bagian.startswith(nama + "="):
                return bagian[len(nama) + 1:]
        return None

    def do_GET(self):
        u = urlparse(self.path)
        q = parse_qs(u.query)
        if u.path == "/":
            self._kirim(
                "<h1>Lab Bug Bounty Lokal</h1>"
                "<p>Lab latihan di mesin sendiri. Lihat SCOPE-AND-ETHICS.md.</p>"
                "<ul>"
                "<li>/search?q= untuk reflected XSS</li>"
                "<li>/user?id= untuk IDOR</li>"
                "<li>/fetch?url= untuk SSRF</li>"
                "<li>/login untuk login demo</li>"
                "<li>/admin untuk cek cookie role</li>"
                "<li>/dashboard untuk halaman sesudah login</li>"
                "</ul>"
            )
        elif u.path == "/search":
            kata = q.get("q", [""])[0]
            self._kirim("<h1>Hasil cari: " + kata + "</h1><p><a href='/'>Kembali</a></p>")
        elif u.path == "/user":
            uid = q.get("id", [""])[0]
            orang = USERS.get(uid)
            if orang is None:
                self._kirim("<h1>Pengguna tidak ditemukan</h1>", 404)
            else:
                self._kirim(
                    "<h1>" + orang["nama"] + "</h1>"
                    "<p>Email: " + orang["email"] + "</p>"
                    "<p>Saldo: Rp" + str(orang["saldo"]) + "</p>"
                )
        elif u.path == "/fetch":
            target = q.get("url", [""])[0]
            if not target.startswith("http://127.0.0.1:8766/"):
                self._kirim("<h1>URL di luar lab ditolak</h1>", 400)
                return
            try:
                with urllib.request.urlopen(target, timeout=5) as respons:
                    isi = respons.read().decode("utf-8", "replace")
            except Exception as galat:
                self._kirim("<h1>Gagal mengambil URL: " + str(galat) + "</h1>", 502)
                return
            self._kirim("<h1>Hasil fetch:</h1><pre>" + isi + "</pre>")
        elif u.path == "/login":
            self._kirim(
                "<h1>Login Demo</h1>"
                "<p>Username: demo, password: demo1234</p>"
                "<form method='post' action='/login'>"
                "<input name='username' placeholder='username'> "
                "<input name='password' type='password' placeholder='password'> "
                "<button type='submit'>Masuk</button></form>"
            )
        elif u.path == "/dashboard":
            if self._cookie("session") != "demo":
                self._kirim("<h1>Harus login dulu</h1>", 401)
            else:
                self._kirim("<h1>Dashboard demo</h1><p>Halo demo.</p>")
        elif u.path == "/admin":
            if self._cookie("role") == "admin":
                self._kirim("<h1>Panel admin</h1><p>Data rahasia demo: total pengguna 3.</p>")
            else:
                self._kirim("<h1>Akses ditolak</h1><p>Role kamu bukan admin.</p>", 403)
        else:
            self._kirim("<h1>Tidak ditemukan</h1>", 404)

    def do_POST(self):
        u = urlparse(self.path)
        if u.path != "/login":
            self._kirim("<h1>Tidak ditemukan</h1>", 404)
            return
        panjang = int(self.headers.get("Content-Length", 0))
        badan = self.rfile.read(panjang).decode()
        data = parse_qs(badan)
        nama = data.get("username", [""])[0]
        sandi = data.get("password", [""])[0]
        if nama == LOGIN_DEMO["username"] and sandi == LOGIN_DEMO["password"]:
            self._kirim(
                "<h1>Login berhasil</h1><p><a href='/dashboard'>Ke dashboard</a></p>",
                200,
                {"Set-Cookie": "session=demo; Path=/, role=user; Path=/"},
            )
        else:
            self._kirim("<h1>Username atau password salah</h1>", 401)

    def log_message(self, format, *args):
        pass


if __name__ == "__main__":
    server = ThreadingHTTPServer(("127.0.0.1", 8766), Handler)
    print("Lab jalan di http://127.0.0.1:8766/")
    server.serve_forever()
