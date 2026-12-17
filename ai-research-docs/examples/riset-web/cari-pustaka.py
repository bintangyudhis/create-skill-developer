"""Cari pustaka lewat API Crossref tanpa kunci.

Crossref tidak butuh kunci API untuk pencarian dasar. Skrip ini memakai
urllib dari pustaka standar Python saja, jadi tidak ada dependensi luar.

Jalankan: python3 cari-pustaka.py "large language model summarization"
"""

import json
import sys
import urllib.parse
import urllib.request

API = "https://api.crossref.org/works"


def cari(query, jumlah=5):
    params = urllib.parse.urlencode(
        {
            "query": query,
            "rows": jumlah,
            "select": "DOI,title,author,published,created,container-title,type",
            "filter": "type:journal-article,type:proceedings-article,type:posted-content",
        }
    )
    req = urllib.request.Request(
        f"{API}?{params}",
        headers={"User-Agent": "ai-research-docs contoh/1.0 (mailto:contoh@example.com)"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.load(resp)
    hasil = []
    for item in data["message"]["items"]:
        judul = (item.get("title") or ["(tanpa judul)"])[0]
        penulis = ", ".join(
            f"{a.get('given', '')} {a.get('family', '')}".strip()
            for a in item.get("author", [])[:3]
        )
        tahun = (item.get("published") or {}).get("date-parts", [[None]])[0][0]
        if tahun is None:
            tahun = (item.get("created") or {}).get("date-parts", [[None]])[0][0]
        hasil.append(
            {
                "judul": judul,
                "penulis": penulis or "(tanpa penulis)",
                "tahun": tahun,
                "doi": item.get("DOI", ""),
                "tipe": item.get("type", ""),
            }
        )
    return hasil


def main():
    query = sys.argv[1] if len(sys.argv) > 1 else "large language model summarization"
    hasil = cari(query)
    print(f"Query: {query}")
    print(f"Jumlah hasil: {len(hasil)}")
    for i, h in enumerate(hasil, 1):
        print(f"{i}. {h['judul']}")
        print(f"   {h['penulis']} ({h['tahun']}) {h['tipe']}")
        print(f"   DOI: https://doi.org/{h['doi']}")


if __name__ == "__main__":
    main()
