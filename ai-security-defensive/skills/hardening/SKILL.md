---
name: hardening
description: Keraskan aplikasi web dan API: security header, auth dan sesi, rate limit, dan konfigurasi aman framework umum. Pakai saat menyiapkan proyek baru, sebelum deploy, dan saat menutup temuan header atau auth dari hasil scan.
---

# Hardening

Hardening menutup permukaan serangan yang paling sering dipakai: header hilang, sesi lemah, login tanpa batas, dan konfigurasi default yang longgar.

Potongan konfigurasi siap pakai ada di `templates/security-headers.md`.

## 1. Security header

Header minimal yang harus ada di tiap respons:

| Header | Nilai yang dipakai | Gunanya |
|---|---|---|
| `Strict-Transport-Security` | `max-age=63072000; includeSubDomains; preload` | Paksa HTTPS |
| `X-Content-Type-Options` | `nosniff` | Cegah browser menebak content type |
| `X-Frame-Options` | `SAMEORIGIN` | Cegah clickjacking lewat iframe luar |
| `Referrer-Policy` | `strict-origin-when-cross-origin` | Batasi info referrer |
| `Permissions-Policy` | `camera=(), microphone=(), geolocation=()` | Matikan fitur browser yang tidak dipakai |
| `Content-Security-Policy` | Sesuai kebutuhan aplikasi, mulai dari `default-src 'self'` | Batasi sumber skrip dan aset |

Periksa header aplikasi yang sudah live:

```bash
curl -sI https://contoh.app
```

Bila CSP belum dipasang, jangan langsung pasang yang ketat di produksi. Pasang dulu mode `Content-Security-Policy-Report-Only`, baca laporan pelanggaran, lalu naikkan ke mode blokir.

## 2. Auth dan sesi

- Kata sandi di-hash dengan bcrypt atau argon2. Jangan pernah menyimpan atau mencatat kata sandi plain text.
- Login gagal dibatasi. Contoh: 5 kali gagal per 15 menit per IP, lalu kunci sementara. Respons gagal login generik, jangan beri tahu apakah email atau kata sandi yang salah.
- Sesi punya masa berlaku. Sesi idle kedaluwarsa. Logout membatalkan sesi di server, bukan hanya menghapus cookie di browser.
- Cookie sesi memakai flag `HttpOnly`, `Secure`, dan `SameSite=Lax` atau `Strict`.
- Secret sesi dan JWT diambil dari env. Jangan hardcode di kode.
- Reset kata sandi memakai token sekali pakai dengan masa berlaku pendek, dan token disimpan dalam bentuk hash.
- Bila memakai JWT, verifikasi signature dan masa berlaku di server. Jangan percaya klaim dari client tanpa verifikasi.

## 3. Rate limit

Terapkan rate limit pada:

- Login dan register: ketat, misalnya 5 percobaan per 15 menit per IP.
- Endpoint tulis publik: formulir kontak, buat tautan, komentar.
- API: misalnya 60 request per menit per token, sesuai kebutuhan.

Contoh pola di Next.js route handler, tanpa dependensi baru:

```js
const hits = new Map()

export function rateLimited(ip, max = 5, windowMs = 15 * 60 * 1000) {
  const now = Date.now()
  const list = (hits.get(ip) || []).filter((t) => now - t < windowMs)
  list.push(now)
  hits.set(ip, list)
  return list.length > max
}
```

Catatan: pola di atas hanya contoh logika. Di produksi, simpan hitungan di store bersama seperti Redis, karena memory per instance hilang saat restart dan tidak sinkron antar instance.

## 4. Konfigurasi aman framework umum

### Next.js

- Matikan header `X-Powered-By` dengan `poweredByHeader: false` di `next.config`.
- Jangan simpan secret di variabel `NEXT_PUBLIC_*`.
- Validasi input di route handler dan server action, bukan hanya di form client.
- Pasang header lewat `next.config` atau middleware, lihat `templates/security-headers.md`.

### Laravel

- `APP_DEBUG=false` di produksi. Debug aktif membocorkan stack trace dan env.
- `APP_KEY` dari env, jangan commit nilai aslinya.
- Pakai rate limiter bawaan Laravel pada route login dan API.
- Validasi lewat Form Request, query lewat Eloquent atau query builder berparameter.
- File upload simpan di storage yang tidak bisa dieksekusi, sajikan lewat route dengan cek akses.

### Nginx

- Sembunyikan versi dengan `server_tokens off`.
- Pasang header keamanan di blok server.
- Batasi ukuran body dengan `client_max_body_size`, misalnya `10m`.
- Jangan sajikan folder `.git` atau `.env` ke publik.

## 5. Verifikasi setelah hardening

1. `curl -sI` pada halaman utama dan satu halaman login, periksa header ada.
2. Panggil satu endpoint terlindungi tanpa login, pastikan 401 atau redirect login.
3. Coba login gagal 6 kali berturut-turut, pastikan percobaan ke-6 dibatasi.
4. Buka halaman dengan mode report CSP bila baru dipasang, pastikan tidak ada pelanggaran dari aset sendiri.

Catat hasil keempat cek ini di laporan rilis. Hardening tanpa bukti cek hanya klaim.

Untuk detail tiap topik di atas, lihat OWASP Cheat Sheet Series, kumpulan panduan praktis per topik seperti auth, sesi, dan upload file.
