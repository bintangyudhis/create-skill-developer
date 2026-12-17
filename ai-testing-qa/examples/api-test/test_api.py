"""API test contoh untuk server demo di server.py.

Yang dites: status, skema respons, auth, dan edge case. Server
dinyalakan otomatis oleh fixture, tidak perlu jalan manual.
"""

import threading

import httpx
import pytest
from http.server import ThreadingHTTPServer

from server import Handler

BASE = "http://127.0.0.1:8765"
HEADER = {"Authorization": "Bearer token-demo-123"}


@pytest.fixture(scope="module")
def server():
    srv = ThreadingHTTPServer(("127.0.0.1", 8765), Handler)
    utas = threading.Thread(target=srv.serve_forever, daemon=True)
    utas.start()
    yield srv
    srv.shutdown()


@pytest.fixture(scope="module")
def client(server):
    with httpx.Client(base_url=BASE, timeout=5, trust_env=False) as c:
        yield c


def test_health_tanpa_auth(client):
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}


def test_daftar_pengguna_butuh_token(client):
    r = client.get("/pengguna")
    assert r.status_code == 401
    assert r.json()["error"] == "token tidak valid"


def test_daftar_pengguna_dengan_token(client):
    r = client.get("/pengguna", headers=HEADER)
    assert r.status_code == 200
    data = r.json()
    assert isinstance(data, list)
    assert len(data) == 2
    assert data[0]["nama"] == "Bintang"


def test_detail_pengguna_skema_lengkap(client):
    r = client.get("/pengguna/1", headers=HEADER)
    assert r.status_code == 200
    data = r.json()
    assert set(data.keys()) == {"id", "nama", "email"}
    assert isinstance(data["id"], int)
    assert "@" in data["email"]


def test_detail_pengguna_tidak_ada(client):
    r = client.get("/pengguna/99", headers=HEADER)
    assert r.status_code == 404
    assert "tidak ditemukan" in r.json()["error"]


def test_detail_pengguna_id_bukan_angka(client):
    r = client.get("/pengguna/abc", headers=HEADER)
    assert r.status_code == 400


def test_buat_pengguna_berhasil(client):
    r = client.post(
        "/pengguna",
        headers=HEADER,
        json={"nama": "Revansa", "email": "revansa@contoh.id"},
    )
    assert r.status_code == 201
    assert r.json()["nama"] == "Revansa"
    assert r.json()["id"] == 3


def test_buat_pengguna_tanpa_nama_ditolak(client):
    r = client.post("/pengguna", headers=HEADER, json={"email": "x@contoh.id"})
    assert r.status_code == 422


def test_buat_pengguna_email_tidak_valid_ditolak(client):
    r = client.post(
        "/pengguna", headers=HEADER, json={"nama": "X", "email": "bukan-email"}
    )
    assert r.status_code == 422


def test_rute_tidak_dikenal(client):
    r = client.get("/tidak-ada", headers=HEADER)
    assert r.status_code == 404
