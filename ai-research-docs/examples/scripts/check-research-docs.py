"""Pemeriksa repo ai-research-docs.

Yang diperiksa: tanpa em dash, en dash, dan emoji di berkas Markdown,
LICENSE ada, README memuat panduan 5 menit, kelima skill punya
frontmatter name dan description, dan contoh Python memberi hasil
yang diharapkan.

Jalankan dari akar repo: python3 examples/scripts/check-research-docs.py
"""

import re
import subprocess
import sys
from pathlib import Path

AKAR = Path(__file__).resolve().parent.parent.parent
GAGAL = []


def periksa(kondisi, pesan):
    if kondisi:
        print(f"OK: {pesan}")
    else:
        print(f"GAGAL: {pesan}")
        GAGAL.append(pesan)


def main():
    md_files = [p for p in AKAR.rglob("*.md") if ".git" not in p.parts]
    for p in md_files:
        teks = p.read_text(encoding="utf-8")
        periksa("—" not in teks, f"{p.relative_to(AKAR)} tanpa em dash")
        periksa("–" not in teks, f"{p.relative_to(AKAR)} tanpa en dash")
        periksa(not re.search(r"[\U0001F300-\U0001FAFF\u2600-\u27BF]", teks),
                f"{p.relative_to(AKAR)} tanpa emoji")
    periksa((AKAR / "LICENSE").exists(), "LICENSE ada")
    readme = (AKAR / "README.md").read_text(encoding="utf-8")
    periksa("5 menit" in readme, "README memuat panduan 5 menit")
    for skill in ["riset-web", "ringkasan", "penulisan-teknis", "sitasi", "telaah-literatur"]:
        sk = (AKAR / "skills" / skill / "SKILL.md").read_text(encoding="utf-8")
        periksa(sk.startswith("---\nname: "), f"skill {skill} punya frontmatter name")
        periksa("description: " in sk.split("---")[1], f"skill {skill} punya description")

    hasil = subprocess.run(
        [sys.executable, "examples/ringkasan/ringkas.py",
         "examples/ringkasan/dokumen-contoh.md", "3"],
        capture_output=True, text=True, cwd=AKAR,
    )
    periksa(hasil.returncode == 0 and "ringkasan: 3 kalimat" in hasil.stdout,
            "ringkas.py memberi 3 kalimat")

    hasil = subprocess.run(
        [sys.executable, "examples/sitasi/sitasi.py", "examples/sitasi/referensi.bib"],
        capture_output=True, text=True, cwd=AKAR,
    )
    periksa(hasil.returncode == 0 and "Entri ditemukan: 3" in hasil.stdout,
            "sitasi.py memformat 3 entri")

    hasil = subprocess.run(
        [sys.executable, "examples/telaah-literatur/periksa-kesenjangan.py",
         "examples/telaah-literatur/tabel-perbandingan.md"],
        capture_output=True, text=True, cwd=AKAR,
    )
    periksa(hasil.returncode == 0 and "Total kesenjangan: 1" in hasil.stdout,
            "periksa-kesenjangan.py menemukan 1 kesenjangan")

    hasil = subprocess.run(
        [sys.executable, "examples/penulisan-teknis/periksa-struktur.py",
         "examples/penulisan-teknis/dokumen-contoh.md"],
        capture_output=True, text=True, cwd=AKAR,
    )
    periksa(hasil.returncode == 0 and "Lolos" in hasil.stdout,
            "periksa-struktur.py menyatakan dokumen lolos")

    if GAGAL:
        print(f"\n{len(GAGAL)} pemeriksaan gagal.")
        return 1
    print("\nSemua pemeriksaan lolos.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
