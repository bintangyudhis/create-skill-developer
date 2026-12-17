---
name: docker-build
description: "Bangun image Docker yang benar: Dockerfile multi-stage, compose untuk dev, optimasi ukuran image, healthcheck, dan scan keamanan. Pakai saat pengguna minta Dockerfile, compose, atau perbaikan image yang besar, lambat, atau tidak aman. Hanya untuk proyek milik sendiri."
---

# Docker Build

Sumber: `docker/compose` (Apache-2.0, commit `0efe34149d01`), `moby/moby` (Apache-2.0, commit `b006e92f1dfd`), `docker/docs` (Apache-2.0, commit `79433868d479`). Detail skor ada di `CURATION.md`.

## 1. Tulis Dockerfile multi-stage

Satu stage untuk build, satu stage untuk jalan. Stage jalan hanya membawa hasil build dan runtime, bukan toolchain.

Contoh dari repo ini, `examples/demo-app/Dockerfile`:

```dockerfile
FROM node:24-alpine AS build
WORKDIR /app
COPY package.json ./
RUN npm install --omit=dev

FROM node:24-alpine AS runtime
WORKDIR /app
COPY --from=build /app/node_modules ./node_modules
COPY server.js ./
USER node
EXPOSE 3000
HEALTHCHECK --interval=30s --timeout=3s CMD wget -qO- http://127.0.0.1:3000/health || exit 1
CMD ["node", "server.js"]
```

Aturan yang dipakai di contoh itu:

- Pakai tag versi yang spesifik, contohnya `node:24-alpine`, bukan `latest`.
- Salin berkas dependensi dulu, lalu install, baru salin kode. Urutan ini memakai cache layer.
- Jangan jalan sebagai root. Pakai `USER node`.
- Tambah `HEALTHCHECK` yang memanggil endpoint `/health` yang benar-benar ada.
- Satu proses per container. Jangan jalankan dua layanan dalam satu container.

## 2. Periksa Dockerfile sebelum build

Jalankan Hadolint (`hadolint/hadolint`, GPL-3.0, 12577 stars, commit `4c99fc1cc39b`):

```bash
hadolint examples/demo-app/Dockerfile
```

Perbaiki semua temuan level error sebelum build. Temuan umum: tag `latest`, tidak ada `USER`, dan `COPY . .` sebelum install dependensi.

Lalu scan image setelah build dengan Trivy (`aquasecurity/trivy`, Apache-2.0, 40176 stars, commit `775a5e4b4ce7`):

```bash
docker build -t demo-app:1.0 examples/demo-app
trivy image demo-app:1.0
```

Perbaiki temuan CRITICAL dengan menaikkan versi base image atau dependensi. Jangan menandai temuan CRITICAL sebagai diterima tanpa catatan.

## 3. Tulis compose untuk dev

Contoh dari repo ini, `examples/demo-app/compose.yaml`:

```yaml
services:
  app:
    build: .
    ports:
      - "3000:3000"
    environment:
      - PORT=3000
    healthcheck:
      test: ["CMD", "wget", "-qO-", "http://127.0.0.1:3000/health"]
      interval: 30s
      timeout: 3s
      retries: 3
```

Aturan compose:

- Pakai `healthcheck` supaya service lain bisa menunggu aplikasi siap, bukan sekadar container jalan.
- Secret lewat environment dari berkas `.env` yang tidak di-commit, bukan ditulis langsung di compose.
- Volume hanya untuk data dev. Jangan mount kode produksi dari host.
- Satu compose untuk dev, satu compose atau manifest lain untuk produksi. Jangan pakai compose dev di produksi tanpa review.

Jalankan dev:

```bash
docker compose up --build
curl -s http://127.0.0.1:3000/health
```

## 4. Optimasi ukuran image

Periksa ukuran sebelum dan sesudah:

```bash
docker images demo-app
```

Cara yang terbukti mengecilkan image:

- Base image Alpine atau slim, bukan image penuh.
- Multi-stage, seperti langkah 1.
- `.dockerignore` yang mengecualikan `node_modules`, `.git`, dan berkas tes.
- Satu `RUN` untuk install lalu hapus cache di perintah yang sama, supaya cache tidak tersimpan di layer.

Input ke output nyata: aplikasi demo di repo ini memakai Node tanpa dependensi, jadi `node_modules` kosong dan image runtime hanya berisi Node Alpine plus satu berkas `server.js`. Hasil tes health endpoint ada di `TESTED.md`.

## 5. Batas

- Skill ini tidak menggantikan review keamanan image produksi. Jalankan Trivy dan Checkov sebelum deploy.
- Build Docker, Hadolint, dan Trivy masih untested di VM ini karena Docker tidak ada di VM ini. Lihat `TESTED.md`.
- Jangan jalankan container dari image yang tidak kamu kenal sumbernya. Periksa Dockerfile dan registry sebelum pull.
