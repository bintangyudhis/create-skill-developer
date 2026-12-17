# Template Security Header

Potongan konfigurasi siap salin. Sesuaikan CSP dengan aset yang dipakai aplikasimu.

## Next.js, di next.config.js

```js
const headers = [
  {
    key: "Strict-Transport-Security",
    value: "max-age=63072000; includeSubDomains; preload",
  },
  { key: "X-Content-Type-Options", value: "nosniff" },
  { key: "X-Frame-Options", value: "SAMEORIGIN" },
  { key: "Referrer-Policy", value: "strict-origin-when-cross-origin" },
  {
    key: "Permissions-Policy",
    value: "camera=(), microphone=(), geolocation=()",
  },
]

module.exports = {
  poweredByHeader: false,
  async headers() {
    return [{ source: "/(.*)", headers }]
  },
}
```

## Laravel, di middleware atau web server

Pasang header lewat middleware global:

```php
return [
    'X-Content-Type-Options' => 'nosniff',
    'X-Frame-Options' => 'SAMEORIGIN',
    'Referrer-Policy' => 'strict-origin-when-cross-origin',
    'Permissions-Policy' => 'camera=(), microphone=(), geolocation=()',
];
```

Pastikan `APP_DEBUG=false` di `.env` produksi.

## Nginx, di blok server

```nginx
server_tokens off;
add_header Strict-Transport-Security "max-age=63072000; includeSubDomains; preload" always;
add_header X-Content-Type-Options "nosniff" always;
add_header X-Frame-Options "SAMEORIGIN" always;
add_header Referrer-Policy "strict-origin-when-cross-origin" always;
add_header Permissions-Policy "camera=(), microphone=(), geolocation=()" always;
client_max_body_size 10m;
```

## Content Security Policy, contoh awal

Mulai dari mode report dulu bila aplikasi sudah jalan:

```text
Content-Security-Policy-Report-Only: default-src 'self'; img-src 'self' data: https:; script-src 'self'
```

Setelah tidak ada pelanggaran dari aset sendiri, naikkan ke mode blokir dengan header `Content-Security-Policy` yang sama.
