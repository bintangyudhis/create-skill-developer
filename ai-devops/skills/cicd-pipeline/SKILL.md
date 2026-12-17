---
name: cicd-pipeline
description: "Bangun pipeline CI/CD: lint, tes, build, scan, dan deploy dalam urutan yang benar, dengan caching dan secret yang aman. Pakai saat pengguna minta pipeline, template CI, atau perbaikan pipeline yang lambat, rapuh, atau membocorkan secret. Template ada di templates/ci-pipeline.md sebagai dokumen, bukan file workflow."
---

# CI/CD Pipeline

Sumber: `nektos/act` (MIT, 72925 stars, commit `9ae6f10002ba`) untuk tes pipeline lokal, `github/github-mcp-server` (MIT, 35219 stars, commit `4a307cb0dcac`) untuk akses repo, `aquasecurity/trivy` (Apache-2.0, commit `775a5e4b4ce7`) untuk scan image, `bridgecrewio/checkov` (Apache-2.0, 9218 stars, commit `375ed1dc5ea2`) untuk scan IaC. Detail skor ada di `CURATION.md`.

## 1. Urutan pipeline yang benar

Urutan baku, tiap tahap gagal menghentikan tahap sesudahnya:

1. Checkout dan install dependensi dengan cache.
2. Lint dan format check.
3. Tes unit.
4. Build.
5. Scan keamanan (Trivy untuk image, Checkov untuk IaC, pemindai secret untuk repo).
6. Deploy, hanya dari branch main dan hanya bila semua tahap sebelumnya lolos.

Template lengkap ada di `templates/ci-pipeline.md`. Salin dari sana, jangan tulis pipeline dari ingatan. Template itu dokumen, bukan file workflow yang di-push, karena repo ini tidak memakai folder `.github/workflows/`.

## 2. Caching

Cache yang benar menghemat menit, cache yang salah menyembunyikan bug:

- Kunci cache memakai hash berkas lock, contohnya `package-lock.json`. Bila lock berubah, cache lama tidak dipakai.
- Jangan cache hasil build antar branch yang berbeda tanpa kunci branch.
- Bila build gagal setelah cache dihapus, itu bukti cache lama menutupi masalah. Perbaiki masalahnya, jangan kembalikan cache lama.

## 3. Secret management

Aturan yang tidak bisa ditawar:

- Secret hanya lewat secret store CI, contohnya GitHub Secrets. Jangan tulis secret di berkas, log, atau perintah pipeline.
- Secret tidak pernah dicetak. Bila log pipeline menampilkan secret, putar secret itu dan perbaiki pipeline.
- Token deploy punya scope paling kecil dan masa berlaku paling pendek yang masih bisa jalan.
- Periksa repo dengan pemindai secret sebelum push. Contoh di program ini memakai gitleaks di repo saudara, dan pola yang sama berlaku di sini.

## 4. Tes pipeline secara lokal

Pakai act (`nektos/act`, MIT) untuk menjalankan workflow GitHub Actions di mesin lokal:

```bash
act -j test
```

Hasil yang benar: job `test` lolos lokal dengan perintah yang sama seperti di CI. Bila lolos lokal tapi gagal di CI, periksa versi runtime dan variabel lingkungan, bukan ubah tes supaya lolos.

## 5. Contoh input ke output

Input: pengguna minta pipeline untuk aplikasi Node dengan tes dan deploy ke satu server.

Output: pipeline dari `templates/ci-pipeline.md` yang disesuaikan, dengan job `test` berisi `npm ci`, `npm run lint`, dan `npm test`, job `build` berisi `docker build`, job `scan` berisi Trivy, dan job `deploy` yang hanya jalan di branch main setelah semua job lolos.

## 6. Batas

- Template pipeline masih untested karena tidak ada runner CI dan tidak ada Docker di VM ini. Lihat `TESTED.md`.
- Act, Trivy, dan Checkov juga untested di VM ini.
- Jangan jalankan pipeline deploy ke produksi dari branch fitur. Deploy produksi hanya dari main dan hanya setelah review.
