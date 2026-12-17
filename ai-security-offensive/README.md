# ai-security-offensive

Skill pentest ofensif untuk pengujian yang SAH: recon, enumerasi, eksploitasi di lab sendiri, dan pelaporan. Alur memakai PTES dan OWASP WSTG. Semua contoh memakai lab lokal di `127.0.0.1` atau target latihan resmi yang dijalankan di mesin sendiri.

Dikurasi Yudhis (bintangyudhis). Lihat `CURATION.md` untuk skor dan bukti tiap sumber.

Baca `SCOPE-AND-ETHICS.md` dulu sebelum memakai skill apa pun di repo ini. Repo ini hanya untuk sistem milik sendiri, sistem dengan izin tertulis, atau program bug bounty resmi di dalam scope program.

## Mulai dalam 5 menit

1. Salin satu skill ke folder skill agenmu. Contoh Claude Code:

```bash
mkdir -p ~/.claude/skills
cp -r skills/pentest-methodology ~/.claude/skills/
cp -r skills/web-vuln-xss ~/.claude/skills/
```

2. Jalankan lab lokal di repo ini:

```bash
python3 examples/lab/lab.py
```

Buka `http://127.0.0.1:8765/` di browser. Lab ini sengaja rentan untuk latihan di mesin sendiri.

3. Buktikan satu celah di lab, misalnya reflected XSS:

```bash
curl -s "http://127.0.0.1:8765/search?q=%3Cscript%3Ealert(1)%3C/script%3E"
```

Respons berisi tag script mentah. Itu bukti celahnya. Lihat skill `web-vuln-xss` untuk penjelasan dan perbaikan.

4. Tulis temuanmu di `templates/pentest-report.md`.

## Isi repo

| Folder | Isi |
|---|---|
| `skills/pentest-methodology` | Alur PTES dan OWASP WSTG, dokumen scope dan rules of engagement |
| `skills/recon-enumeration` | Subfinder, httpx, ffuf di target yang diizinkan |
| `skills/web-vuln-sqli` | SQLi: cara mengenali dan membuktikan tanpa merusak data |
| `skills/web-vuln-xss` | XSS reflected dan stored, contoh nyata di lab repo ini |
| `skills/web-vuln-idor-ssrf` | IDOR dan SSRF, contoh nyata di lab repo ini |
| `skills/auth-bypass` | Kelemahan login dan sesi, tanpa tool brute force |
| `skills/reporting-exploitation` | Nuclei dan ZAP di lab sendiri, dari temuan ke laporan |
| `templates/pentest-report.md` | Template laporan pentest siap isi |
| `examples/lab/lab.py` | Lab lokal Python tanpa dependensi, XSS, IDOR, SSRF, dan login demo |
| `SCOPE-AND-ETHICS.md` | Batas etika yang wajib dibaca dulu |
| `CURATION.md` | Tabel skor tiap sumber: stars, lisensi, aktivitas, hasil baca kode |
| `TESTED.md` | Hasil tes setup yang benar-benar dijalankan |

## Batas yang dijaga

- Repo ini TIDAK berisi payload perusak, tool pemanen kredensial atau cookie sesi, bypass bot atau CAPTCHA, dan panduan menyerang target tanpa izin.
- Repo ini TIDAK berisi workflow GitHub Actions. Token yang dipakai untuk push repo ini hanya punya scope `repo`, tanpa scope `workflow`.
- Jangan pernah commit secret asli. Semua kredensial di repo ini adalah demo lab lokal.
- Tool brute force tidak dipakai. Repo Hydra sudah archived, lihat `CURATION.md`.

## Aturan tulisan repo ini

Tanpa em dash, tanpa en dash, semicolon seminimal mungkin, tanpa emoji, bahasa lugas. Dokumen utama Bahasa Indonesia. SKILL.md boleh campur istilah Inggris yang lazim.

## Lisensi dan atribusi

Karya sendiri di repo ini memakai lisensi MIT, lihat `LICENSE`. Sumber luar memakai lisensi dan atribusi aslinya, lihat `CURATION.md`.
