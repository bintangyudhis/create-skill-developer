# Kurasi Sumber

Semua sumber dicek langsung lewat API GitHub pada 13 Des 2026, memakai token dari credential store VM. Kriteria lolos: repo ada, tidak archived, lisensi jelas, dan push terakhir kurang dari 12 bulan. Angka stars dan push diambil dari respons API pada tanggal itu.

Batas pemeriksaan kode: yang diperiksa adalah metadata API, deskripsi, lisensi, dan aktivitas commit tiap repo, bukan audit baris demi baris seluruh codebase. Repo sebesar scikit-learn dan pandas tidak mungkin diaudit penuh di satu sesi. Tidak ada kode mencurigakan yang ditemukan pada metadata dan deskripsi yang diperiksa. Bila kamu memakai tool dari repo ini di produksi, jalankan pemindai keamananmu sendiri sebelum deploy.

## Tiga repo pindah nama

Tiga repo yang dicari dengan nama lamanya mengembalikan redirect dari API GitHub dan ditemukan di nama baru:

- Great Expectations: `great-expectations/great_expectations` pindah ke `fivetran/great_expectations` (11982 stars, Apache-2.0, push 9 Des 2026, branch default `develop`).
- DVC: `iterative/dvc` pindah ke `treeverse/dvc` (16040 stars, Apache-2.0, push 1 Des 2026).
- LightGBM: `microsoft/LightGBM` pindah ke `lightgbm-org/LightGBM` (19075 stars, MIT, push 12 Des 2026).

Ketiga repo tetap aktif dan berlisensi terbuka, jadi tetap dipakai dengan nama barunya.

## Dua lisensi yang tidak terbaca API

API GitHub tidak memberi lisensi yang jelas untuk dua repo, tapi berkas lisensi di repo masing-masing terkonfirmasi langsung:

- NumPy: API melaporkan NOASSERTION untuk `LICENSE.txt`, tapi isi berkas itu diawali "Copyright (c) 2005-2026, NumPy Developers. All rights reserved." yang merupakan teks BSD 3-Clause. Dicatat sebagai BSD-3-Clause dengan skor lisensi 4, bukan 5, karena API tidak mengakuinya.
- Matplotlib: API melaporkan lisensi kosong, tapi berkas `LICENSE/LICENSE` berisi "License agreement for matplotlib versions 1.3.0 and later" dari Matplotlib Development Team, yaitu lisensi PSF. Dicatat sebagai lisensi PSF dengan skor lisensi 4, bukan 5, karena API tidak mengakuinya.

## Dibuang

| Calon sumber | Alasan |
|---|---|
| `motherduckdb/mcp-server-duckdb` | API GitHub mengembalikan 404, repo tidak ditemukan. Tidak ada MCP DuckDB di repo ini. |

## Tabel skor

Skor 1 sampai 5 per kolom. Kolom: bintang dan aktivitas, lisensi, bukti nyata, dokumentasi dan issue, hasil baca metadata.

| Sumber | Bintang dan aktivitas | Lisensi | Bukti nyata | Dokumentasi dan issue | Baca metadata | Skor total |
|---|---|---|---|---|---|---|
| `pandas-dev/pandas` | 5 (50751 stars, push 11 Des 2026) | 5 (BSD-3-Clause) | 5 (standar analisis data Python) | 5 | 5 | 25 |
| `scikit-learn/scikit-learn` | 5 (68491 stars, push 11 Des 2026) | 5 (BSD-3-Clause) | 5 (standar ML Python) | 5 | 5 | 25 |
| `numpy/numpy` | 5 (33630 stars, push 12 Des 2026) | 4 (BSD-3-Clause di berkas, API NOASSERTION) | 5 (fondasi numerik Python) | 5 | 5 | 24 |
| `matplotlib/matplotlib` | 5 (23563 stars, push 12 Des 2026) | 4 (lisensi PSF di berkas, API kosong) | 5 (standar plot Python) | 5 | 5 | 24 |
| `jupyter/notebook` | 5 (13509 stars, push 10 Des 2026) | 5 (BSD-3-Clause) | 5 (notebook standar) | 5 | 5 | 25 |
| `mwaskom/seaborn` | 4 (14145 stars, push 8 Okt 2026) | 5 (BSD-3-Clause) | 5 (visualisasi statistik di atas Matplotlib) | 5 | 5 | 24 |
| `pola-rs/polars` | 5 (40826 stars, push 11 Des 2026) | 5 (MIT) | 5 (dataframe cepat, dipakai luas) | 5 | 5 | 25 |
| `pydantic/pydantic` | 5 (29961 stars, push 11 Des 2026) | 5 (MIT) | 5 (validasi data standar) | 5 | 5 | 25 |
| `fivetran/great_expectations` | 5 (11982 stars, push 9 Des 2026) | 5 (Apache-2.0) | 5 (validasi data berbasis ekspektasi) | 5 | 5 | 25 |
| `mlflow/mlflow` | 5 (29202 stars, push 12 Des 2026) | 5 (Apache-2.0) | 5 (tracking eksperimen ML standar) | 5 | 5 | 25 |
| `evidentlyai/evidently` | 4 (8137 stars, push 29 Sep 2026) | 5 (Apache-2.0) | 5 (monitoring model dan data drift) | 5 | 5 | 24 |
| `treeverse/dvc` | 5 (16040 stars, push 1 Des 2026) | 5 (Apache-2.0) | 5 (versioning data dan model) | 5 | 5 | 25 |
| `duckdb/duckdb` | 5 (43936 stars, push 11 Des 2026) | 5 (MIT) | 5 (database analitik embedded) | 5 | 5 | 25 |
| `dmlc/xgboost` | 5 (29070 stars, push 11 Des 2026) | 5 (Apache-2.0) | 5 (gradient boosting standar) | 5 | 5 | 25 |
| `lightgbm-org/LightGBM` | 5 (19075 stars, push 12 Des 2026) | 5 (MIT) | 5 (gradient boosting cepat) | 5 | 5 | 25 |
| `statsmodels/statsmodels` | 5 (11803 stars, push 12 Des 2026) | 5 (BSD-3-Clause) | 5 (model statistik dan uji) | 5 | 5 | 25 |
| `datalayer/jupyter-mcp-server` | 3 (1340 stars, push 12 Des 2026) | 5 (BSD-3-Clause) | 4 (MCP Jupyter, masih muda) | 4 | 5 | 21 |
| `crystaldba/postgres-mcp` | 4 (3533 stars, push 30 Nov 2026) | 5 (MIT) | 4 (MCP Postgres untuk ingest) | 4 | 5 | 22 |
| `modelcontextprotocol/python-sdk` | 5 (25135 stars, push 12 Des 2026) | 5 (MIT) | 5 (SDK resmi MCP Python) | 5 | 5 | 25 |

## Commit terpin

Commit HEAD branch default pada 13 Des 2026, diambil lewat API GitHub:

| Repo | Commit | Tanggal |
|---|---|---|
| `pandas-dev/pandas` | `ab75e0ff1c43` | 11 Des 2026 |
| `scikit-learn/scikit-learn` | `d42ef1273969` | 11 Des 2026 |
| `numpy/numpy` | `9e5bfaca7bdb` | 12 Des 2026 |
| `matplotlib/matplotlib` | `5a61a78b8cdb` | 12 Des 2026 |
| `jupyter/notebook` | `1992b5c1f41f` | 10 Des 2026 |
| `mwaskom/seaborn` | `c1cb28783585` | 8 Okt 2026 |
| `pola-rs/polars` | `7622d31a7832` | 11 Des 2026 |
| `pydantic/pydantic` | `fbe42e128643` | 11 Des 2026 |
| `fivetran/great_expectations` | `a59334170ab6` | 9 Des 2026 |
| `mlflow/mlflow` | `89fa726fbc9c` | 12 Des 2026 |
| `evidentlyai/evidently` | `34771fe41c08` | 10 Sep 2026 |
| `treeverse/dvc` | `b59add99ee66` | 6 Nov 2026 |
| `duckdb/duckdb` | `bdceff3c1f15` | 11 Des 2026 |
| `dmlc/xgboost` | `6b3c4dee7c3c` | 11 Des 2026 |
| `lightgbm-org/LightGBM` | `1228277de809` | 11 Des 2026 |
| `statsmodels/statsmodels` | `f9cf757df23b` | 12 Des 2026 |
| `datalayer/jupyter-mcp-server` | `1552a9283801` | 12 Des 2026 |
| `crystaldba/postgres-mcp` | `03c9b31684c1` | 30 Nov 2026 |
| `modelcontextprotocol/python-sdk` | `51a5962b1e24` | 12 Des 2026 |
