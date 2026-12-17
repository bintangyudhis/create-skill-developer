# ai-data-ml

Skill analisis data dan machine learning siap pakai untuk agen coding: membersihkan data, eksplorasi, visualisasi, notebook yang bisa diulang, pipeline ML end to end, evaluasi model, dan data engineering dasar. Repo ini berisi lima skill, tiga catatan MCP, dan tiga contoh yang benar-benar dijalankan di VM ini.

Dikurasi Yudhis (bintangyudhis). Lihat `CURATION.md` untuk skor dan bukti tiap sumber. Lihat `TESTED.md` untuk hasil tes yang benar-benar dijalankan di VM ini.

## Kenapa repo ini layak dibangun

Analisis data dan ML adalah bagian yang paling mudah dikarang oleh AI: notebook yang tidak pernah dijalankan, metrik yang dikutip tanpa split yang benar, dan pipeline yang hanya ada di teks. Repo ini layak karena sumber utamanya lolos verifikasi langsung lewat API GitHub pada 13 Des 2026: semua repo ada, tidak archived, lisensi jelas, dan push terakhir kurang dari 12 bulan. Tiga contoh di repo ini dijalankan sungguhan dan angkanya tercatat di `TESTED.md`, bukan angka karangan. Yang tidak bisa dites di VM ini diberi label `untested` beserta alasannya.

Dua keputusan kurasi yang penting. Pertama, tiga repo pindah nama dan ditemukan lewat redirect API: Great Expectations sekarang `fivetran/great_expectations`, DVC sekarang `treeverse/dvc`, LightGBM sekarang `lightgbm-org/LightGBM`. Ketiga repo tetap aktif dan berlisensi terbuka. Kedua, lisensi NumPy dan Matplotlib tidak terbaca API GitHub (NumPy dilaporkan NOASSERTION, Matplotlib dilaporkan tanpa lisensi), tapi berkas lisensi di repo masing-masing terkonfirmasi: NumPy memakai BSD 3-Clause dan Matplotlib memakai lisensi PSF. Keduanya tetap dipakai dan dicatat apa adanya di `CURATION.md`.

## Mulai dalam 5 menit

1. Pilih skill yang kamu butuhkan. Daftar lengkap ada di bawah.
2. Salin folder skill ke folder skill agenmu. Contoh Claude Code:

```bash
mkdir -p ~/.claude/skills
cp -r skills/analisis-data ~/.claude/skills/
cp -r skills/notebook-reproducible ~/.claude/skills/
cp -r skills/pipeline-ml ~/.claude/skills/
cp -r skills/evaluasi-model ~/.claude/skills/
cp -r skills/data-engineering ~/.claude/skills/
```

Untuk Cursor, salin isi tiap `SKILL.md` ke `.cursor/rules/` di proyekmu. Detail lengkap ada di `setup.md`.

3. Jalankan contoh analisis dan lihat angka nyatanya:

```bash
python3 examples/analisis/analisis_penjualan.py
```

Hasil yang benar: 30 baris masuk, 26 baris bersih, total pendapatan Rp12,581,000. Angka lengkap ada di `TESTED.md`.

4. Jalankan pipeline ML end to end:

```bash
python3 examples/pipeline/train_model.py
```

Hasil yang benar: akurasi test 0.9333 pada dataset Iris, 120 baris train dan 30 baris test.

5. Jalankan pemeriksa contoh di repo ini:

```bash
python3 examples/scripts/check-data-ml.py
```

Hasil yang benar: semua pemeriksaan lolos dan kode keluar 0.

## Isi repo

| Folder | Isi |
|---|---|
| `skills/analisis-data` | Membersihkan data, eksplorasi, visualisasi, contoh nyata CSV penjualan |
| `skills/notebook-reproducible` | Notebook yang bisa diulang, struktur, dokumentasi, seed dan versi |
| `skills/pipeline-ml` | Data ke fitur ke model ke evaluasi, contoh end to end Iris |
| `skills/evaluasi-model` | Metrik yang benar, train dan test split, membaca hasil tanpa klaim berlebih |
| `skills/data-engineering` | Ingest, transformasi, validasi skema, versioning data |
| `examples/data/` | Dataset contoh buatan sendiri plus hasil bersihnya |
| `examples/analisis/` | Skrip analisis pandas dan grafik pendapatan per kategori |
| `examples/pipeline/` | Skrip training scikit-learn dan hasil evaluasinya |
| `examples/validasi/` | Skrip validasi skema Pydantic untuk CSV penjualan |
| `examples/notebook/` | Notebook contoh yang strukturnya sama dengan skrip analisis |
| `examples/scripts/check-data-ml.py` | Pemeriksa contoh dan aturan tulisan repo ini |
| `mcp/` | Catatan MCP Jupyter, Postgres, dan Python SDK |

## Aturan tulisan repo ini

Semua dokumen di repo ini mengikuti aturan yang sama, tanpa kecuali:

- Tanpa karakter em dash (U+2014) dan tanpa karakter en dash (U+2013). Pakai koma, titik, titik dua, atau tanda kurung.
- Titik koma seminimal mungkin.
- Tanpa emoji.
- Bahasa lugas, tanpa kata marketing hasil generate.
- Dokumen utama Bahasa Indonesia. SKILL.md boleh campur istilah Inggris yang lazim.

Skrip `examples/scripts/check-data-ml.py` memeriksa aturan ini pada berkas Markdown repo ini. Bila ada satu dokumen di repo ini yang melanggar aturan di atas, itu kegagalan. Laporkan sebagai issue.

## Sumber

Sumber utama, lengkap dengan skor dan commit terpin, ada di `CURATION.md`:

- pandas (`pandas-dev/pandas`, BSD-3-Clause), scikit-learn (`scikit-learn/scikit-learn`, BSD-3-Clause), NumPy (`numpy/numpy`, BSD-3-Clause), Matplotlib (`matplotlib/matplotlib`, lisensi PSF), Jupyter Notebook (`jupyter/notebook`, BSD-3-Clause), Seaborn (`mwaskom/seaborn`, BSD-3-Clause), Polars (`pola-rs/polars`, MIT), Pydantic (`pydantic/pydantic`, MIT), Great Expectations (`fivetran/great_expectations`, Apache-2.0), MLflow (`mlflow/mlflow`, Apache-2.0), Evidently (`evidentlyai/evidently`, Apache-2.0), DVC (`treeverse/dvc`, Apache-2.0), DuckDB (`duckdb/duckdb`, MIT), XGBoost (`dmlc/xgboost`, Apache-2.0), LightGBM (`lightgbm-org/LightGBM`, MIT), statsmodels (`statsmodels/statsmodels`, BSD-3-Clause).
- MCP: Jupyter MCP Server (`datalayer/jupyter-mcp-server`, BSD-3-Clause), Postgres MCP (`crystaldba/postgres-mcp`, MIT), Python SDK (`modelcontextprotocol/python-sdk`, MIT).

Karya di repo ini memakai lisensi MIT, lihat `LICENSE`. Dataset contoh dibuat sendiri dan bebas dipakai. Kode contoh ditulis dari dokumentasi sumber di atas, bukan dari ingatan, dan tiap sumber dicantumkan beserta lisensinya.
