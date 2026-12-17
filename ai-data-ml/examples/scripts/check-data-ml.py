"""Pemeriksa repo ai-data-ml: aturan tulisan, contoh yang bisa jalan, dan berkas wajib.

Jalankan dari root repo:

    python3 examples/scripts/check-data-ml.py

Kode keluar 0 bila semua pemeriksaan lolos.
"""

import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
VENV_PYTHON = os.path.expanduser("~/.venvs/ml-test/bin/python")
SYSTEM_PYTHON = sys.executable

GAGAL = []


def periksa(nama, kondisi, detail=""):
    status = "lolos" if kondisi else "GAGAL"
    print(f"[{status}] {nama}" + (f": {detail}" if detail else ""))
    if not kondisi:
        GAGAL.append(nama)


def ada_emoji(teks):
    for huruf in teks:
        kode = ord(huruf)
        if 0x1F000 <= kode <= 0x1FAFF or 0x2600 <= kode <= 0x27BF or kode == 0xFE0F:
            return True
    return False


def cek_tulisan():
    for jalan, _, berkas_list in os.walk(ROOT):
        if ".git" in jalan:
            continue
        for nama in berkas_list:
            if not nama.endswith(".md"):
                continue
            jalur = os.path.join(jalan, nama)
            with open(jalur, encoding="utf-8") as f:
                isi = f.read()
            relatif = os.path.relpath(jalur, ROOT)
            periksa(f"tanpa em dash di {relatif}", "\u2014" not in isi)
            periksa(f"tanpa en dash di {relatif}", "\u2013" not in isi)
            periksa(f"tanpa emoji di {relatif}", not ada_emoji(isi))


def jalankan(python, skrip, kunci):
    hasil = subprocess.run(
        [python, skrip], capture_output=True, text=True, cwd=ROOT, timeout=300
    )
    ok = hasil.returncode == 0 and all(k in hasil.stdout for k in kunci)
    periksa(f"jalan: {os.path.basename(skrip)}", ok, hasil.stdout.strip().splitlines()[-1] if hasil.stdout else hasil.stderr[-200:])
    return hasil


def main():
    cek_tulisan()

    periksa("LICENSE ada", os.path.exists(os.path.join(ROOT, "LICENSE")))
    with open(os.path.join(ROOT, "README.md"), encoding="utf-8") as f:
        readme = f.read()
    periksa("README memuat panduan 5 menit", "5 menit" in readme)

    import pandas as pd

    df = pd.read_csv(os.path.join(ROOT, "examples", "data", "contoh-penjualan.csv"))
    periksa("dataset contoh 30 baris", len(df) == 30, f"{len(df)} baris")
    periksa("dataset punya 6 kolom", list(df.columns) == ["tanggal", "produk", "kategori", "jumlah", "harga_satuan", "toko"])

    with open(os.path.join(ROOT, "examples", "notebook", "contoh-notebook.ipynb"), encoding="utf-8") as f:
        nb = json.load(f)
    periksa("notebook format nbformat 4", nb.get("nbformat") == 4)
    periksa("notebook punya 9 sel", len(nb.get("cells", [])) == 9)
    periksa("notebook tanpa output tersimpan", all(not c.get("outputs") for c in nb["cells"] if c["cell_type"] == "code"))

    python = VENV_PYTHON if os.path.exists(VENV_PYTHON) else SYSTEM_PYTHON
    jalankan(python, "examples/analisis/analisis_penjualan.py", ["Baris bersih: 26", "Total pendapatan: Rp12,581,000"])
    jalankan(python, "examples/pipeline/train_model.py", ["Akurasi test: 0.9333"])
    jalankan(python, "examples/validasi/validasi_skema.py", ["Baris valid: 27", "Baris tidak valid: 3"])

    bersih = pd.read_csv(os.path.join(ROOT, "examples", "data", "penjualan-bersih.csv"))
    periksa("berkas bersih 26 baris", len(bersih) == 26, f"{len(bersih)} baris")
    periksa("grafik pendapatan ada", os.path.exists(os.path.join(ROOT, "examples", "analisis", "pendapatan-per-kategori.png")))
    periksa("hasil evaluasi ada", os.path.exists(os.path.join(ROOT, "examples", "pipeline", "hasil-evaluasi.txt")))

    print()
    if GAGAL:
        print(f"Gagal: {len(GAGAL)} pemeriksaan")
        for nama in GAGAL:
            print(f"  - {nama}")
        sys.exit(1)
    print("Semua pemeriksaan lolos")


if __name__ == "__main__":
    main()
