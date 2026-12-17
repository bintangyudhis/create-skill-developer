# ai-security-defensive

Skill keamanan defensif untuk agen AI: review kode aman, SAST dan DAST, scan dependensi dan secret, hardening, threat modeling, checklist OWASP dan ASVS, dan incident response.

Dikurasi Yudhis (bintangyudhis). Skill di sini diadaptasi dari skill lokal Yudhis dan sumber open source terverifikasi. Lihat `CURATION.md` untuk skor dan bukti tiap sumber.

## Mulai dalam 5 menit

1. Salin satu skill ke folder skill agenmu. Contoh Claude Code:

```bash
mkdir -p ~/.claude/skills
cp -r skills/secure-code-review ~/.claude/skills/
cp -r skills/dependency-secret-scan ~/.claude/skills/
```

2. Buka proyekmu, lalu panggil skillnya. Contoh perintah:

```text
Pakai skill secure-code-review untuk memeriksa route login ini.
```

3. Untuk proyek baru, mulai dari `templates/threat-model.md`, isi, lalu ikuti `skills/threat-modeling/SKILL.md`.

4. Untuk latihan scan tanpa risiko, pakai `examples/fixture/`. Semua secret di sana palsu dan dibuat untuk latihan.

## Isi repo

| Folder | Isi |
|---|---|
| `skills/secure-code-review` | Membaca kode dan menemukan celah umum, contoh rentan lawan aman |
| `skills/sast-dast` | Semgrep, CodeQL, ZAP, Nuclei: cara jalan, cara baca hasil |
| `skills/dependency-secret-scan` | Scan dependensi dan secret ter-commit, cara memperbaiki temuan |
| `skills/hardening` | Security header, auth dan sesi, rate limit, konfigurasi aman framework umum |
| `skills/threat-modeling` | Memetakan aset, ancaman, dan mitigasi, dengan contoh |
| `skills/owasp-checklist` | Checklist OWASP Top 10 dan ASVS untuk rilis |
| `skills/incident-response` | Langkah saat kebocoran atau serangan |
| `mcp/` | Konfigurasi MCP terverifikasi: GitHub MCP server |
| `templates/ci-security.yml` | Template CI security, salin manual ke `.github/workflows/`, jangan di-push dari repo ini |
| `templates/security-headers.md` | Potongan konfigurasi header untuk Next.js, Laravel, dan Nginx |
| `templates/incident-response-runbook.md` | Runbook incident response siap isi |
| `templates/threat-model.md` | Template threat model |
| `templates/security-review-report.md` | Template laporan review keamanan |
| `examples/fixture/` | Kode latihan rentan dan secret palsu untuk uji scan |
| `CURATION.md` | Tabel skor tiap sumber: stars, lisensi, aktivitas, hasil baca kode |
| `TESTED.md` | Hasil tes setup yang benar-benar dijalankan |

## Batas yang dijaga

- Semua skill ini defensif. Hanya uji sistem yang kamu miliki. Jangan uji sistem orang lain.
- Repo ini TIDAK berisi workflow GitHub Actions. Token yang dipakai untuk push repo ini hanya punya scope `repo`, tanpa scope `workflow`. Template CI ada di `templates/ci-security.yml` dan harus disalin manual ke repo target.
- Jangan pernah commit secret asli. Lihat skill `dependency-secret-scan` untuk cara memeriksa riwayat git sebelum push.

## Aturan tulisan repo ini

Tanpa em dash, tanpa en dash, semicolon seminimal mungkin, tanpa emoji, bahasa lugas. Dokumen utama Bahasa Indonesia. SKILL.md boleh campur istilah Inggris yang lazim.

## Lisensi dan atribusi

Karya sendiri di repo ini memakai lisensi MIT, lihat `LICENSE`. Skill lokal Yudhis diadaptasi, bukan disalin mentah. Sumber luar memakai lisensi dan atribusi aslinya, lihat `CURATION.md`.
