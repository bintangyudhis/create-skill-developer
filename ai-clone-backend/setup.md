# Cara Pasang

## Skill berkas

Skill di repo ini adalah folder berisi `SKILL.md`. Salin folder skill ke folder skill agenmu.

Claude Code:

```bash
mkdir -p ~/.claude/skills
cp -r skills/api-behavior-analysis ~/.claude/skills/
cp -r skills/database-schema-design ~/.claude/skills/
cp -r skills/endpoint-auth-queue-design ~/.claude/skills/
cp -r skills/contract-testing ~/.claude/skills/
```

Cursor: salin folder skill ke `.cursor/rules/` di proyekmu. Periksa nama skill tidak bentrok dengan aturan yang sudah ada.

## Tool yang dibutuhkan

| Tool | Untuk | Status di VM ini |
|---|---|---|
| Python 3.12 | Server contoh dan tes kontrak | Terpasang, teruji jalan |
| PyYAML 6.0.1 | Skrip validasi OpenAPI | Terpasang, teruji jalan |
| jsonschema | Validasi skema respons di tes kontrak | Terpasang, teruji jalan |
| SQLite 3 | Skema contoh | Terpasang, teruji jalan |
| Node 24 | BullMQ, Ajv, dan MCP lewat npx | Terpasang, versi teruji jalan |
| FastAPI, Express, NestJS | Framework referensi | Belum dipasang, untested |
| Prisma, Drizzle, TypeORM | ORM dan migrasi | Belum dipasang, untested |
| Schemathesis, Pact | Tes kontrak otomatis | Belum dipasang, untested |
| Supabase MCP | Kelola skema Postgres lewat MCP | Butuh token Supabase, untested |

## MCP

Salin konfigurasi dari `mcp/supabase-mcp.md` ke konfigurasi MCP agenmu. Jangan tulis token di berkas konfigurasi yang di-commit. Token disimpan di variabel lingkungan.

## Contoh latihan

API toko buku contoh ada di `examples/bookstore-api/`. Jalankan server contoh dan tes kontrak dari root repo:

```bash
python3 examples/bookstore-api/server.py &
python3 examples/bookstore-api/contract-test.py
```

Semua angka hasil tes ada di `TESTED.md`.
