"""Ubah output JSONL Nuclei jadi daftar temuan Markdown.

Pakai: python3 parse-findings.py hasil-nuclei.jsonl > temuan.md
Masuk: satu objek JSON Nuclei per baris, dari flag -jsonl.
Keluar: daftar temuan urut severity, tanpa duplikat matched-at.
Hanya stdlib, tanpa dependensi.
"""

import json
import sys

URUTAN = {"critical": 0, "high": 1, "medium": 2, "low": 3, "info": 4, "unknown": 5}


def baca(path):
    temuan = []
    lihat = set()
    with open(path, encoding="utf-8") as berkas:
        for baris in berkas:
            baris = baris.strip()
            if not baris:
                continue
            try:
                data = json.loads(baris)
            except json.JSONDecodeError:
                print("Baris bukan JSON, dilewati: " + baris[:80], file=sys.stderr)
                continue
            kunci = (data.get("template-id", ""), data.get("matched-at", ""))
            if kunci in lihat:
                continue
            lihat.add(kunci)
            info = data.get("info", {})
            temuan.append(
                {
                    "severity": str(info.get("severity", "unknown")).lower(),
                    "nama": info.get("name", data.get("template-id", "?")),
                    "template": data.get("template-id", "?"),
                    "url": data.get("matched-at", data.get("host", "?")),
                    "deskripsi": info.get("description", ""),
                    "curl": data.get("curl-command", ""),
                }
            )
    temuan.sort(key=lambda t: (URUTAN.get(t["severity"], 5), t["url"]))
    return temuan


def tulis(temuan):
    print("# Daftar Temuan")
    print("")
    print("Total: " + str(len(temuan)) + " temuan unik.")
    print("")
    for nomor, item in enumerate(temuan, 1):
        print("## " + str(nomor) + ". " + item["nama"] + " [" + item["severity"] + "]")
        print("")
        print("Template: " + item["template"])
        print("URL: " + item["url"])
        if item["deskripsi"]:
            print("Deskripsi: " + item["deskripsi"])
        if item["curl"]:
            print("Reproduksi: `" + item["curl"] + "`")
        print("")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Pakai: python3 parse-findings.py hasil-nuclei.jsonl", file=sys.stderr)
        sys.exit(1)
    tulis(baca(sys.argv[1]))
