"""Pemeriksa contoh dan aturan tulisan repo ai-automation.

Memeriksa: tanpa em dash, en dash, dan emoji di semua berkas
Markdown, LICENSE ada, README memuat panduan 5 menit, kelima skill
punya frontmatter name dan description, JSON workflow valid, dan
semua contoh Python bisa dikompilasi.

Pemakaian:
  python3 examples/scripts/check-automation.py
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SKILLS = ["workflow-n8n", "scraping-legal", "workflow-agent", "otomasi-tugas-harian", "integrasi-api"]
FAILURES = []


def check(condition, message):
    if condition:
        print(f"OK: {message}")
    else:
        print(f"GAGAL: {message}")
        FAILURES.append(message)


def main():
    for path in sorted(ROOT.rglob("*.md")):
        text = path.read_text(encoding="utf-8")
        check("\u2014" not in text, f"tanpa em dash di {path.relative_to(ROOT)}")
        check("\u2013" not in text, f"tanpa en dash di {path.relative_to(ROOT)}")
        check(not re.search(r"[\U0001F300-\U0001FAFF]", text), f"tanpa emoji di {path.relative_to(ROOT)}")
    check((ROOT / "LICENSE").exists(), "LICENSE ada")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    check("5 menit" in readme, "README memuat panduan 5 menit")
    for skill in SKILLS:
        text = (ROOT / "skills" / skill / "SKILL.md").read_text(encoding="utf-8")
        check(text.startswith("---\nname: " + skill + "\n"), f"frontmatter name {skill}")
        check("description:" in text, f"frontmatter description {skill}")
    workflow = json.loads((ROOT / "examples/workflow-n8n/workflow-contoh.json").read_text(encoding="utf-8"))
    check(len(workflow["nodes"]) == 3, "workflow contoh punya 3 node")
    check(workflow["nodes"][0]["name"] == "Manual Trigger", "workflow mulai dari Manual Trigger")
    for path in sorted(ROOT.rglob("*.py")):
        compile(path.read_text(encoding="utf-8"), str(path), "exec")
        print(f"OK: kompilasi {path.relative_to(ROOT)}")
    if FAILURES:
        print(f"\n{len(FAILURES)} pemeriksaan gagal")
        return 1
    print("\nSemua pemeriksaan lolos")
    return 0


if __name__ == "__main__":
    sys.exit(main())
