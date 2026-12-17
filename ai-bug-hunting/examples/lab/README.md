# Lab Bug Bounty Lokal

Lab latihan di mesin sendiri, Python 3.12.3, tanpa dependensi. Lab ini SENGAJA rentan. Jangan menjalankannya di server yang bisa diakses orang lain.

## Jalankan

```bash
python3 lab.py
```

Buka `http://127.0.0.1:8766/` di browser.

## Endpoint latihan

| Endpoint | Latihan | Kredensial demo |
|---|---|---|
| `/search?q=` | Reflected XSS | - |
| `/user?id=` | IDOR, profil 1 sampai 3 | - |
| `/fetch?url=` | SSRF, hanya boleh ke 127.0.0.1:8766 | - |
| `/login` | Login demo | demo dan demo1234 |
| `/admin` | Cek cookie role | - |
| `/dashboard` | Halaman sesudah login | - |

## Contoh cepat

```bash
curl -s "http://127.0.0.1:8766/search?q=%3Cscript%3Ealert(1)%3C/script%3E"
curl -s "http://127.0.0.1:8766/user?id=2"
curl -s "http://127.0.0.1:8766/fetch?url=http://127.0.0.1:8766/"
curl -s -X POST -d "username=demo&password=demo1234" "http://127.0.0.1:8766/login"
curl -s -H "Cookie: session=demo; role=admin" "http://127.0.0.1:8766/admin"
```

Semua data di lab ini fiktif. Tidak ada data nyata.
