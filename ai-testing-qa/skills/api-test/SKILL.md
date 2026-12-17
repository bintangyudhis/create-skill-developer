---
name: api-test
description: "Menguji endpoint API dengan httpx, pytest, atau Schemathesis: status, skema respons, auth, dan edge case, dengan contoh nyata yang dijalankan. Pakai saat pengguna minta tes endpoint REST, pemeriksaan kontrak API, atau penjelasan cara mengetes auth dan validasi."
---

# API Test

Sumber: `encode/httpx` (BSD-3-Clause, commit `e347fb5e93b9`), `schemathesis/schemathesis` (MIT, commit `fe4e342241cf`), `usebruno/bruno` (MIT, commit `9c3f52428c13`), `pytest-dev/pytest` (MIT, commit `31c93e405dc6`). Detail skor ada di `CURATION.md`.

## 1. Empat hal yang selalu dites pada tiap endpoint

- Status: kode yang kembali sesuai dengan yang dijanjikan, termasuk 201 saat membuat dan 404 saat tidak ada.
- Skema: bentuk JSON yang kembali punya kunci dan tipe yang dijanjikan, bukan hanya status yang benar.
- Auth: tanpa token ditolak 401, dengan token salah ditolak 401, dengan token benar lolos.
- Edge case: id bukan angka, badan bukan JSON, field wajib hilang, dan email tidak valid.

Contoh nyata dari repo ini, `examples/api-test/test_api.py`, 10 tes lolos ke server demo `server.py`:

```python
def test_detail_pengguna_skema_lengkap(client):
    r = client.get("/pengguna/1", headers=HEADER)
    assert r.status_code == 200
    data = r.json()
    assert set(data.keys()) == {"id", "nama", "email"}
    assert isinstance(data["id"], int)
    assert "@" in data["email"]
```

## 2. Server tes dinyalakan oleh fixture, bukan manual

Fixture pytest menyalakan server demo di thread sendiri sebelum tes dan mematikannya sesudah tes. Tes tidak bergantung pada server yang sudah jalan di terminal lain, jadi bisa jalan di CI tanpa langkah manual.

```python
@pytest.fixture(scope="module")
def server():
    srv = ThreadingHTTPServer(("127.0.0.1", 8765), Handler)
    utas = threading.Thread(target=srv.serve_forever, daemon=True)
    utas.start()
    yield srv
    srv.shutdown()
```

## 3. Perangkap proxy pada localhost

Saat pertama ditulis, tes ini gagal dengan `httpx.InvalidURL: Invalid port`, padahal server jalan. Penyebabnya: httpx membaca proxy dari environment dan meneruskan request localhost ke proxy. Perbaikannya adalah `trust_env=False` pada client, supaya request ke server lokal tidak lewat proxy. Ini dicatat di `TESTED.md` karena jebakan yang sama akan muncul di mesin lain yang memakai proxy.

```python
with httpx.Client(base_url=BASE, timeout=5, trust_env=False) as c:
    yield c
```

## 4. Tes kontrak dengan Schemathesis

Bila API punya spesifikasi OpenAPI, Schemathesis bisa membangkitkan ratusan kasus otomatis dari spesifikasi itu: nilai yang tidak sesuai skema, parameter hilang, dan tipe yang salah. Itu pelengkap, bukan pengganti tes yang ditulis tangan: tes tangan membuktikan perilaku bisnis seperti pesan error yang benar, Schemathesis membuktikan API tidak melanggar kontraknya sendiri. Schemathesis dikurasi di repo ini tapi belum dijalankan, lihat `TESTED.md`.

## 5. Bruno untuk eksplorasi manual

Bruno adalah klien API open source untuk mencoba endpoint dengan tangan sebelum menulis tes otomatis. Alur yang benar: coba di Bruno sampai respons dipahami, lalu kunci perilaku itu dalam tes pytest. Jangan jadikan koleksi Bruno sebagai satu-satunya tes, karena koleksi itu tidak jalan otomatis di CI dan tidak memberi laporan lolos atau gagal yang bisa dibaca mesin.

## 6. Menjalankan tes

```bash
python3 -m pytest -q examples/api-test/test_api.py
```

Hasil yang benar: 10 passed. Server demo bisa juga dijalankan manual untuk dicoba dengan tangan:

```bash
python3 examples/api-test/server.py
```

Lalu coba dengan curl:

```bash
curl http://127.0.0.1:8765/health
curl -H "Authorization: Bearer token-demo-123" http://127.0.0.1:8765/pengguna
```

## 7. Tanda API test yang buruk

- Hanya memeriksa status 200, tanpa memeriksa isi respons.
- Tes memakai server produksi atau data produksi.
- Token asli ditulis di dalam tes, bukan token demo atau token yang dibuat per tes.
- Tes bergantung pada urutan jalan, seperti tes kedua memakai data yang dibuat tes pertama tanpa membuatnya sendiri.
- Pesan error tidak diperiksa, jadi perubahan pesan yang merusak klien tidak ketahuan.
