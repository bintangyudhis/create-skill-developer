"""Pemeriksa contoh dan aturan tulisan repo ai-testing-qa.

Jalankan dari root repo: python3 examples/scripts/check-testing-qa.py
Kode keluar 0 bila semua pemeriksaan lolos.
"""

import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
MASALAH = []


def cek(kondisi, pesan):
    if not kondisi:
        MASALAH.append(pesan)


def main():
    md_files = sorted(ROOT.rglob("*.md"))
    cek(len(md_files) >= 10, f"berkas Markdown kurang dari 10, ada {len(md_files)}")
    for f in md_files:
        teks = f.read_text(encoding="utf-8")
        cek("\u2014" not in teks, f"{f.relative_to(ROOT)} memuat em dash")
        cek("\u2013" not in teks, f"{f.relative_to(ROOT)} memuat en dash")
        cek("\U0001f600" not in teks, f"{f.relative_to(ROOT)} memuat emoji")
    cek((ROOT / "LICENSE").exists(), "LICENSE tidak ada")
    cek("5 menit" in (ROOT / "README.md").read_text(encoding="utf-8"),
        "README tidak memuat panduan 5 menit")

    for skill in ["unit-test", "e2e-test", "load-test", "api-test",
                  "strategi-testing"]:
        p = ROOT / "skills" / skill / "SKILL.md"
        cek(p.exists(), f"skill {skill} tidak ada")
        if p.exists():
            teks = p.read_text(encoding="utf-8")
            cek(teks.startswith("---\nname:"), f"skill {skill} tanpa frontmatter")
            cek("description:" in teks, f"skill {skill} tanpa description")

    hasil = subprocess.run(
        [sys.executable, "-m", "pytest", "-q",
         "examples/unit-python/test_kalkulator.py",
         "examples/api-test/test_api.py"],
        cwd=ROOT, capture_output=True, text=True)
    cek(hasil.returncode == 0,
        f"pytest contoh gagal:\n{hasil.stdout}\n{hasil.stderr}")
    cek("23 passed" in hasil.stdout,
        f"pytest contoh bukan 23 passed:\n{hasil.stdout}")

    if MASALAH:
        print("GAGAL:")
        for m in MASALAH:
            print(f"- {m}")
        return 1
    print("Semua pemeriksaan lolos.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
