# Setup

Cara memasang skill dari repo ini ke agen coding yang kamu pakai.

## Claude Code

Salin folder skill yang kamu butuhkan ke `~/.claude/skills/`:

```bash
mkdir -p ~/.claude/skills
cp -r skills/docker-build ~/.claude/skills/
cp -r skills/cicd-pipeline ~/.claude/skills/
cp -r skills/iac-terraform ~/.claude/skills/
cp -r skills/monitoring-logging ~/.claude/skills/
cp -r skills/deploy-strategy ~/.claude/skills/
```

Mulai sesi baru supaya skill terbaca. Panggil skill dengan namanya saat tugasnya cocok, contohnya: "pakai skill docker-build untuk Dockerfile ini".

## Cursor

Salin isi tiap `SKILL.md` ke `.cursor/rules/` di proyekmu, satu berkas per skill. Contoh:

```bash
mkdir -p .cursor/rules
cp skills/docker-build/SKILL.md .cursor/rules/docker-build.md
cp skills/cicd-pipeline/SKILL.md .cursor/rules/cicd-pipeline.md
cp skills/iac-terraform/SKILL.md .cursor/rules/iac-terraform.md
cp skills/monitoring-logging/SKILL.md .cursor/rules/monitoring-logging.md
cp skills/deploy-strategy/SKILL.md .cursor/rules/deploy-strategy.md
```

## Agen lain

Skill ini berkas Markdown biasa dengan frontmatter `name` dan `description`. Agen apa pun yang membaca berkas instruksi bisa memakai `SKILL.md` secara langsung. Letakkan folder skill di tempat agenmu membaca instruksi, lalu rujuk namanya di instruksi proyekmu.

## Template

Template di `templates/` adalah dokumen, bukan berkas yang langsung dipakai. Salin isinya ke proyekmu, lalu sesuaikan:

- `templates/ci-pipeline.md`: salin blok YAML ke workflow CI proyekmu, ganti nama job dan perintah tes dengan perintah proyekmu.
- `templates/terraform-module.md`: salin struktur folder dan contoh konfigurasi ke repo IaC-mu.
- `templates/prometheus-alerts.md`: salin `prometheus.yml` dan aturan alert ke stack monitoring-mu.
- `templates/deployment-manifests.md`: salin manifest ke repo Kubernetes-mu, ganti nama image dan jumlah replika.

Perhatian: repo ini tidak memakai folder `.github/workflows/`, jadi template pipeline memang sengaja berbentuk dokumen. Jangan membuat folder itu di repo ini.

## Aplikasi demo

Aplikasi demo memakai Node tanpa dependensi dan Python standar saja:

```bash
node examples/demo-app/server.js &
curl -s http://127.0.0.1:3000/health
kill %1
python3 examples/scripts/check-devops.py
```

Docker, Terraform, dan OpenTofu tidak dibutuhkan untuk tes di atas. Perintah yang butuh Docker atau Terraform diberi label `untested` di `TESTED.md` karena dua tool itu tidak ada di VM ini.

## MCP

Catatan MCP ada di `mcp/github-mcp.md` dan `mcp/terraform-mcp.md`. Keduanya memakai perintah `claude mcp add` dan masih untested karena tidak ada instalasi Claude Code di VM ini.
