# Setup

## Memasang skill

Salin folder skill yang kamu butuhkan ke folder skill agenmu.

Claude Code:

```bash
mkdir -p ~/.claude/skills
cp -r skills/riset-web ~/.claude/skills/
cp -r skills/ringkasan ~/.claude/skills/
cp -r skills/penulisan-teknis ~/.claude/skills/
cp -r skills/sitasi ~/.claude/skills/
cp -r skills/telaah-literatur ~/.claude/skills/
```

Cursor: salin isi tiap `SKILL.md` ke `.cursor/rules/` di proyekmu.

Codex: salin folder skill ke folder skill Codex di mesimu, lalu ikuti
pola katalog `openai/skills` bila kamu memakai skill dari repo itu
juga.

## Menjalankan contoh

Contoh Python di repo ini memakai pustaka standar saja, kecuali
MarkItDown. Python 3.10 atau lebih baru sudah cukup.

```bash
python3 examples/riset-web/cari-pustaka.py "large language model summarization"
python3 examples/ringkasan/ringkas.py examples/ringkasan/dokumen-contoh.md 3
python3 examples/sitasi/sitasi.py examples/sitasi/referensi.bib
python3 examples/telaah-literatur/periksa-kesenjangan.py examples/telaah-literatur/tabel-perbandingan.md
python3 examples/penulisan-teknis/periksa-struktur.py examples/penulisan-teknis/dokumen-contoh.md
python3 examples/scripts/check-research-docs.py
```

MarkItDown dipasang di virtualenv terpisah:

```bash
python3 -m venv ~/.venvs/research-test
~/.venvs/research-test/bin/pip install markitdown
~/.venvs/research-test/bin/python -c "
from markitdown import MarkItDown
r = MarkItDown().convert('examples/ringkasan/dokumen-contoh.md')
print(len(r.text_content))"
```

Hasil yang benar: 3172 karakter.

## MCP

Catatan MCP ada di `mcp/tavily-mcp.md` dan `mcp/exa-mcp.md`.
Keduanya butuh kunci API dari penyedianya dan masih `untested` di VM
ini. Jangan menulis kunci asli di berkas yang di-commit ke Git.
