# Template Pipeline CI/CD

Dokumen ini template, bukan file workflow. Salin blok YAML di bawah ke workflow CI proyekmu, lalu ganti nama perintah dengan perintah proyekmu. Repo ini sengaja tidak memakai folder `.github/workflows/`.

## Alur

Checkout, install dengan cache, lint, tes, build, scan, lalu deploy hanya dari main.

```yaml
name: ci
on:
  push:
    branches: [main]
  pull_request:
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: "24"
          cache: npm
      - run: npm ci
      - run: npm run lint
      - run: npm test
  build:
    needs: test
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: docker build -t demo-app:${{ github.sha }} .
  scan:
    needs: build
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: trivy image demo-app:${{ github.sha }}
      - run: checkov -d .
  deploy:
    needs: [test, build, scan]
    if: github.ref == 'refs/heads/main'
    runs-on: ubuntu-latest
    environment: production
    steps:
      - run: echo "deploy memakai secret dari environment production"
```

## Catatan

- Versi action di-pin, contohnya `actions/checkout@v4`. Jangan pakai `@main` untuk action pihak ketiga.
- Cache memakai berkas lock. Bila tidak ada lock, jangan pakai cache.
- Job `deploy` memakai `environment: production` supaya butuh approval bila environment itu diatur begitu.
- Secret dibaca dari secret store CI, bukan dari berkas. Jangan echo secret ke log.
- Bila satu job gagal, job sesudahnya tidak jalan karena `needs`.

## Status tes

Template ini untested di VM ini. Tidak ada runner CI dan tidak ada Docker di VM ini. Isi YAML-nya diperiksa strukturnya oleh skrip repo ini. Lihat `TESTED.md`.
