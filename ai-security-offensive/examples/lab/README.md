# Lab Lokal

Lab latihan pentest di mesin sendiri. Sengaja rentan, jangan dijalankan di server yang bisa diakses orang lain.

## Jalankan

```bash
python3 lab.py
```

Buka `http://127.0.0.1:8765/` di browser. Tidak butuh dependensi, hanya Python 3 standar.

## Endpoint

| Endpoint | Latihan |
|---|---|
| `/search?q=` | Reflected XSS, input tampil mentah |
| `/user?id=` | IDOR, id 1 sampai 3 tanpa cek pemilik |
| `/fetch?url=` | SSRF, hanya boleh ke `127.0.0.1:8765` |
| `/login` | Login demo, demo / demo1234 |

Semua data fiktif. Kredensial demo tertulis di halaman login dan di kode, supaya latihan bisa jalan.

## Berhenti

Tekan `Ctrl+C` di terminal tempat lab berjalan.
