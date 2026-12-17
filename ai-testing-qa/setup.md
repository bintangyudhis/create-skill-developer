# Setup

## Kebutuhan

- Python 3.10 atau lebih baru, dengan pytest, httpx, dan pytest-cov. Pasang dengan pip:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install pytest httpx pytest-cov
```

Catatan: bila pip menolak karena PEP 668 di distro yang memakai externally managed environment, pakai virtualenv seperti perintah di atas. Jangan pakai `--break-system-packages` pada Python sistem.

- Node.js 18 atau lebih baru, untuk contoh Vitest dan Playwright.

## Pasang skill ke agen

Claude Code:

```bash
mkdir -p ~/.claude/skills
cp -r skills/unit-test ~/.claude/skills/
cp -r skills/e2e-test ~/.claude/skills/
cp -r skills/load-test ~/.claude/skills/
cp -r skills/api-test ~/.claude/skills/
cp -r skills/strategi-testing ~/.claude/skills/
```

Cursor: salin isi tiap `SKILL.md` ke `.cursor/rules/` di proyekmu.

Agen lain yang memakai format skill yang sama: salin folder skill apa adanya, frontmatter `name` dan `description` sudah lengkap.

## Jalankan contoh

Dari root repo, dengan virtualenv aktif:

```bash
python3 -m pytest -q examples/unit-python/test_kalkulator.py examples/api-test/test_api.py
python3 -m pytest -q --cov=kalkulator --cov-report=term examples/unit-python/test_kalkulator.py
python3 examples/scripts/check-testing-qa.py
```

Contoh beban Python butuh server demo jalan dulu di terminal lain:

```bash
python3 examples/api-test/server.py
python3 examples/load-test/beban.py
```

Contoh Vitest, dari folder `examples/unit-js`:

```bash
npm install
npx vitest run
```

Contoh Playwright, dari folder `examples/e2e`, dengan server halaman jalan dulu:

```bash
python3 -m http.server 8000
npx playwright test
```

Bila memasang Playwright pertama kali, jalankan `npx playwright install` untuk mengunduh browsernya.

## MCP

Catatan pemasangan MCP ada di `mcp/`. Perintah `claude mcp add` untuk Playwright MCP masih untested, lihat `TESTED.md`. Jangan pasang MCP ke server yang datanya bukan milikmu tanpa izin pemilik data.
