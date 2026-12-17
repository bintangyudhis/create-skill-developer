# Setup

## Kebutuhan

- Python 3.10 atau lebih baru.
- Pustaka Python: pandas, numpy, matplotlib, seaborn, scikit-learn, pydantic, polars. Pasang dengan pip:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install pandas numpy matplotlib seaborn scikit-learn pydantic polars
```

Catatan: bila pip menolak karena PEP 668 di distro yang memakai externally managed environment, pakai virtualenv seperti perintah di atas. Jangan pakai `--break-system-packages` pada Python sistem.

## Pasang skill ke agen

Claude Code:

```bash
mkdir -p ~/.claude/skills
cp -r skills/analisis-data ~/.claude/skills/
cp -r skills/notebook-reproducible ~/.claude/skills/
cp -r skills/pipeline-ml ~/.claude/skills/
cp -r skills/evaluasi-model ~/.claude/skills/
cp -r skills/data-engineering ~/.claude/skills/
```

Cursor: salin isi tiap `SKILL.md` ke `.cursor/rules/` di proyekmu.

Agen lain yang memakai format skill yang sama: salin folder skill apa adanya, frontmatter `name` dan `description` sudah lengkap.

## Jalankan contoh

Dari root repo, dengan virtualenv aktif:

```bash
python3 examples/analisis/analisis_penjualan.py
python3 examples/pipeline/train_model.py
python3 examples/validasi/validasi_skema.py
python3 examples/scripts/check-data-ml.py
```

Contoh analisis dan validasi memakai dataset di `examples/data/contoh-penjualan.csv`. Contoh pipeline memakai dataset Iris bawaan scikit-learn, jadi tidak perlu unduh data dari internet.

## Notebook contoh

Buka `examples/notebook/contoh-notebook.ipynb` di JupyterLab atau VS Code, lalu jalankan sel dari atas ke bawah. Notebook ini memakai pustaka yang sama dengan contoh analisis dan tidak memakai data dari internet.

## MCP

Catatan pemasangan MCP ada di `mcp/`. Perintah `claude mcp add` untuk ketiga MCP masih untested, lihat `TESTED.md`. Jangan pasang MCP ke server yang datanya bukan milikmu tanpa izin pemilik data.
