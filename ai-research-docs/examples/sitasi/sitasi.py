"""Format sitasi APA 7 dari berkas BibTeX, pustaka standar Python saja.

Parser ini sederhana dan hanya menangani entri @article, @inproceedings,
dan @misc dengan field author, title, journal atau booktitle, volume,
pages, dan year. Untuk BibTeX yang rumit, pakai Zotero atau Pandoc.

Jalankan: python3 sitasi.py referensi.bib
"""

import re
import sys


def parse_bib(teks):
    entri = []
    pola = re.compile(
        r"@(\w+)\{([^,]+),\s*(.*?)\n\}", re.S
    )
    for m in pola.finditer(teks):
        tipe, kunci, isi = m.groups()
        isi = isi.replace("{{", "{").replace("}}", "}")
        field = dict(re.findall(r"(\w+)\s*=\s*\{([^{}]*)\}", isi))
        field["__tipe__"] = tipe
        field["__kunci__"] = kunci.strip()
        entri.append(field)
    return entri


def format_penulis(author):
    if not author:
        return ""
    nama = [a.strip() for a in author.split(" and ")]
    hasil = []
    for n in nama:
        if n.startswith("{"):
            hasil.append(n.strip("{}"))
            continue
        if "," in n:
            keluarga, depan = [p.strip() for p in n.split(",", 1)]
            inisial = "".join(f"{w[0]}." for w in depan.split() if w)
            hasil.append(f"{keluarga}, {inisial}")
        else:
            hasil.append(n)
    if len(hasil) == 1:
        return hasil[0]
    if len(hasil) == 2:
        return f"{hasil[0]}, dan {hasil[1]}"
    return ", ".join(hasil[:-1]) + f", dan {hasil[-1]}"


def format_apa(e):
    penulis = format_penulis(e.get("author", ""))
    tahun = e.get("year", "t.t.")
    judul = e.get("title", "(tanpa judul)")
    sumber = e.get("journal") or e.get("booktitle") or e.get("howpublished") or ""
    volume = e.get("volume", "")
    halaman = e.get("pages", "").replace("--", "-")
    bagian = f"{penulis} ({tahun}). {judul}."
    if sumber:
        bagian += f" {sumber}"
        if volume:
            bagian += f", {volume}"
        if halaman:
            bagian += f", {halaman}"
        bagian += "."
    return bagian


def main():
    berkas = sys.argv[1] if len(sys.argv) > 1 else "referensi.bib"
    with open(berkas, encoding="utf-8") as f:
        entri = parse_bib(f.read())
    print(f"Entri ditemukan: {len(entri)}")
    for e in entri:
        print(f"[{e['__kunci__']}] {format_apa(e)}")


if __name__ == "__main__":
    main()
