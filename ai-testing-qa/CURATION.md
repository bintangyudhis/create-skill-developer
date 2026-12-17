# Kurasi Sumber

Semua sumber dicek langsung lewat API GitHub pada 13 Des 2026, memakai token dari credential store VM. Kriteria lolos: repo ada, tidak archived, lisensi jelas, dan push terakhir kurang dari 12 bulan. Angka stars dan push diambil dari respons API pada tanggal itu.

Batas pemeriksaan kode: yang diperiksa adalah metadata API, deskripsi, lisensi, dan aktivitas commit tiap repo, bukan audit baris demi baris seluruh codebase. Repo sebesar Playwright dan Jest tidak mungkin diaudit penuh di satu sesi. Tidak ada kode mencurigakan yang ditemukan pada metadata dan deskripsi yang diperiksa. Bila kamu memakai tool dari repo ini di produksi, jalankan pemindai keamananmu sendiri sebelum deploy.

## Satu repo pindah nama

Repo yang dicari dengan nama lamanya mengembalikan redirect dari API GitHub dan ditemukan di nama baru:

- coverage.py: `nedbat/coveragepy` pindah ke `coveragepy/coveragepy` (3439 stars, Apache-2.0, push 12 Des 2026, branch default `main`).

Repo tetap aktif dan berlisensi terbuka, jadi tetap dipakai dengan nama barunya.

## Catatan lisensi k6

k6 berlisensi AGPL-3.0. Repo ini hanya menautkan k6 dan menulis skrip k6 sendiri dari dokumentasinya, tanpa menyalin kode k6, jadi tidak ada kewajiban AGPL yang menular ke repo ini. Bila kamu memodifikasi k6 sendiri dan menjalankannya sebagai layanan jaringan, baca kewajiban AGPL-3.0 dulu. Locust (MIT) dicantumkan sebagai alternatif berlisensi permisif untuk skenario yang sama.

## Dibuang

| Calon sumber | Alasan |
|---|---|
| `HypothesisWorks/hypothesis` | API GitHub melaporkan lisensi NOASSERTION, jadi tidak memenuhi kriteria lisensi jelas. Tidak dipakai di repo ini, walau toolnya dikenal baik. |

## Tabel skor

Skor 1 sampai 5 per kolom. Kolom: bintang dan aktivitas, lisensi, bukti nyata, dokumentasi dan issue, hasil baca metadata.

| Sumber | Bintang dan aktivitas | Lisensi | Bukti nyata | Dokumentasi dan issue | Baca metadata | Skor total |
|---|---|---|---|---|---|---|
| `pytest-dev/pytest` | 5 (14949 stars, push 12 Des 2026) | 5 (MIT) | 5 (standar unit test Python) | 5 | 5 | 25 |
| `vitest-dev/vitest` | 5 (17659 stars, push 12 Des 2026) | 5 (MIT) | 5 (standar unit test Vite) | 5 | 5 | 25 |
| `jestjs/jest` | 5 (45459 stars, push 10 Des 2026) | 5 (MIT) | 5 (standar unit test JavaScript) | 5 | 5 | 25 |
| `microsoft/playwright` | 5 (102384 stars, push 12 Des 2026) | 5 (Apache-2.0) | 5 (standar e2e lintas browser) | 5 | 5 | 25 |
| `cypress-io/cypress` | 5 (51059 stars, push 12 Des 2026) | 5 (MIT) | 5 (standar e2e di dalam browser) | 5 | 5 | 25 |
| `grafana/k6` | 5 (32534 stars, push 12 Des 2026) | 4 (AGPL-3.0, lihat catatan di atas) | 5 (standar load test berkode) | 5 | 5 | 24 |
| `locustio/locust` | 5 (28340 stars, push 7 Des 2026) | 5 (MIT) | 5 (load test Python dengan UI web) | 5 | 5 | 25 |
| `encode/httpx` | 5 (16077 stars, push 26 Nov 2026) | 5 (BSD-3-Clause) | 5 (klien HTTP Python modern) | 5 | 5 | 25 |
| `schemathesis/schemathesis` | 4 (3889 stars, push 12 Des 2026) | 5 (MIT) | 5 (tes kontrak dari OpenAPI) | 5 | 5 | 24 |
| `coveragepy/coveragepy` | 4 (3439 stars, push 12 Des 2026) | 5 (Apache-2.0) | 5 (standar coverage Python) | 5 | 5 | 24 |
| `pytest-dev/pytest-cov` | 4 (2086 stars, push 18 Okt 2026) | 5 (MIT) | 5 (plugin coverage untuk pytest) | 5 | 5 | 24 |
| `boxed/mutmut` | 3 (1641 stars, push 6 Des 2026) | 5 (BSD-3-Clause) | 4 (mutation testing Python) | 4 | 5 | 21 |
| `usebruno/bruno` | 5 (48857 stars, push 11 Des 2026) | 5 (MIT) | 5 (klien API open source) | 5 | 5 | 25 |
| `microsoft/playwright-mcp` | 5 (40949 stars, push 11 Des 2026) | 5 (Apache-2.0) | 5 (MCP resmi Playwright) | 5 | 5 | 25 |

## Commit terpin

Commit HEAD branch default pada 13 Des 2026, diambil lewat API GitHub:

| Repo | Commit | Tanggal |
|---|---|---|
| `pytest-dev/pytest` | `31c93e405dc6` | 12 Des 2026 |
| `vitest-dev/vitest` | `6b747fc286a2` | 12 Des 2026 |
| `jestjs/jest` | `a47fa649a8f2` | 10 Des 2026 |
| `microsoft/playwright` | `dcbcc870499b` | 12 Des 2026 |
| `cypress-io/cypress` | `6445d7885778` | 12 Des 2026 |
| `grafana/k6` | `094443d6e3d3` | 12 Des 2026 |
| `locustio/locust` | `ecaf8a3b39ff` | 7 Des 2026 |
| `encode/httpx` | `e347fb5e93b9` | 26 Nov 2026 |
| `schemathesis/schemathesis` | `fe4e342241cf` | 12 Des 2026 |
| `coveragepy/coveragepy` | `4dec1c06b91a` | 12 Des 2026 |
| `pytest-dev/pytest-cov` | `a8cb12601707` | 18 Okt 2026 |
| `boxed/mutmut` | `7b16732c005e` | 6 Des 2026 |
| `usebruno/bruno` | `9c3f52428c13` | 11 Des 2026 |
| `microsoft/playwright-mcp` | `0b105c561e98` | 11 Des 2026 |
