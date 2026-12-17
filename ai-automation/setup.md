# Setup

## Memasang skill

Salin folder skill yang kamu butuhkan ke folder skill agenmu.

Claude Code:

```bash
mkdir -p ~/.claude/skills
cp -r skills/workflow-n8n ~/.claude/skills/
cp -r skills/scraping-legal ~/.claude/skills/
cp -r skills/workflow-agent ~/.claude/skills/
cp -r skills/otomasi-tugas-harian ~/.claude/skills/
cp -r skills/integrasi-api ~/.claude/skills/
```

Untuk Cursor, salin isi tiap `SKILL.md` ke `.cursor/rules/` di
proyekmu.

## Menjalankan contoh

Contoh Python di repo ini memakai pustaka standar saja. Python 3.10
atau lebih baru sudah cukup.

```bash
python3 examples/scripts/check-automation.py
python3 examples/workflow-agent/agent.py
python3 examples/scraping-legal/scrape.py --api
python3 examples/otomasi-harian/rapikan.py /tmp/contoh-unduhan
```

Contoh scraping halaman latihan butuh server lokal:

```bash
cd examples/scraping-legal
python3 -m http.server 8000
python3 scrape.py http://127.0.0.1:8000/practice-site.html
```

Contoh integrasi API butuh server tiruan lokal:

```bash
python3 examples/integrasi-api/mock_server.py
python3 examples/integrasi-api/client.py
```

Workflow n8n di `examples/workflow-n8n/workflow-contoh.json` diimpor
lewat menu Import di n8n, lalu trigger manual dijalankan sekali
sebelum diaktifkan. Butuh n8n yang jalan, lihat skill workflow-n8n.

## MCP

Catatan MCP ada di `mcp/n8n-mcp.md`. Butuh n8n yang jalan dan API key
n8n, dan masih `untested` di VM ini. Jangan menulis kunci asli di
berkas yang di-commit ke Git.
