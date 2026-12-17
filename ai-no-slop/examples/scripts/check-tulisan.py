#!/usr/bin/env python3
"""Periksa teks dari aturan tulisan ai-no-slop.

Memeriksa karakter em dash (U+2014), karakter en dash (U+2013),
emoji, kata hiasan hasil generate, pembuka dan penutup klise,
dan klaim besar tanpa bukti.

Pakai:
    python3 check-tulisan.py berkas.txt [berkas2.txt ...]

Keluar dengan kode 0 bila tidak ada temuan, kode 1 bila ada temuan.
"""

import re
import sys

EM_DASH = "\u2014"
EN_DASH = "\u2013"

BANNED_WORDS = [
    "unlock", "elevate", "empower", "delve", "showcase", "testament",
    "landscape", "journey", "robust", "game-changer", "next-level",
    "seamless", "cutting-edge", "revolutionary", "luar biasa",
    "sangat menarik", "dengan bangga", "tentunya", "era baru",
    "terobosan",
]

CLICHE_OPENERS = [
    "mari kita bahas",
    "pada artikel ini",
    "tanpa basa-basi",
    "mari kita selami",
    "yang perlu kamu tahu",
]

CLICHE_CLOSERS = [
    "semoga membantu",
    "beri tahu saya",
    "apakah kamu mau",
    "let me know",
    "i hope this helps",
]

BIG_CLAIMS = [
    "revolusioner",
    "terbaik di kelasnya",
    "dipercaya ribuan",
    "terdepan di industri",
    "momen penting",
]

EMOJI_RE = re.compile(
    "["
    "\U0001F300-\U0001F5FF"
    "\U0001F600-\U0001F64F"
    "\U0001F680-\U0001F6FF"
    "\U0001F900-\U0001F9FF"
    "\u2600-\u26FF"
    "\u2700-\u27BF"
    "]+"
)


def check_text(text, label):
    findings = []
    for i, line in enumerate(text.splitlines(), start=1):
        if EM_DASH in line:
            findings.append((i, "karakter em dash (U+2014)", line.strip()))
        if EN_DASH in line:
            findings.append((i, "karakter en dash (U+2013)", line.strip()))
        for match in EMOJI_RE.findall(line):
            findings.append((i, "emoji: " + match, line.strip()))
        low = line.lower()
        for word in BANNED_WORDS:
            if word in low:
                findings.append((i, "kata hiasan: " + word, line.strip()))
        for phrase in CLICHE_OPENERS:
            if phrase in low:
                findings.append((i, "pembuka klise: " + phrase, line.strip()))
        for phrase in CLICHE_CLOSERS:
            if phrase in low:
                findings.append((i, "penutup klise: " + phrase, line.strip()))
        for phrase in BIG_CLAIMS:
            if phrase in low:
                findings.append((i, "klaim besar tanpa bukti: " + phrase, line.strip()))
    return findings


def main(argv):
    if len(argv) < 2:
        print("Pakai: python3 check-tulisan.py berkas.txt [berkas2.txt ...]")
        return 2
    total = 0
    for path in argv[1:]:
        with open(path, encoding="utf-8") as handle:
            text = handle.read()
        findings = check_text(text, path)
        total += len(findings)
        print(path + ": " + str(len(findings)) + " temuan")
        for line_no, kind, line in findings:
            print("  baris " + str(line_no) + " [" + kind + "] " + line[:100])
    print("Total temuan: " + str(total))
    return 1 if total > 0 else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
