# ai-bug-hunting

Skill bug bounty yang SAH: recon, alur per jenis celah, otomasi pemindaian, dan penulisan laporan. Semua contoh memakai lab lokal di `127.0.0.1` atau target latihan resmi yang dijalankan di mesin sendiri.

Dikurasi Yudhis (bintangyudhis). Lihat `CURATION.md` untuk skor dan bukti tiap sumber.

Baca `SCOPE-AND-ETHICS.md` dulu sebelum memakai skill apa pun di repo ini. Repo ini hanya untuk program bug bounty resmi di dalam scope program, sistem milik sendiri, atau sistem dengan izin tertulis.

## Mulai dalam 5 menit

1. Salin satu skill ke folder skill agenmu. Contoh Claude Code:

```bash
mkdir -p ~/.claude/skills
cp -r skills/recon-bug-bounty ~/.claude/skills/
cp -r skills/vuln-xss ~/.claude/skills/
```

2. Jalankan lab lokal di repo ini:

```bash
python3 examples/lab/lab.py
```

Buka `http://127.0.0.1:8766/` di browser. Lab ini sengaja rentan untuk latihan di mesin sendiri.

3. Buktikan satu celah di lab, misalnya IDOR:

```bash
curl -s "http://127.0.0.1:8766/user?id=2"
```

Respons menampilkan Budi, pengguna lain, dengan saldo Rp250000. Itu bukti IDOR di lab ini. Lihat skill `vuln-idor` untuk penjelasan dan perbaikan.

4. Pindai lab dengan nuclei dan ubah hasilnya jadi daftar temuan:

```bash
nuclei -u http://127.0.0.1:8766 -t examples/templates/lab-reflected-xss.yaml -jsonl -o hasil.jsonl
python3 examples/scripts/parse-findings.py hasil.jsonl
```

5. Tulis temuanmu di `templates/bug-report.md`.

## Isi repo

| Folder | Isi |
|---|---|
| `skills/recon-bug-bounty` | Subfinder, httpx, katana, gau, dnsx, naabu di target yang diizinkan |
| `skills/vuln-idor` | IDOR, contoh nyata di lab repo ini |
| `skills/vuln-xss` | XSS reflected, contoh nyata di lab dan nuclei |
| `skills/vuln-ssrf` | SSRF, contoh nyata di lab repo ini |
| `skills/vuln-auth-bypass` | Kelemahan login dan sesi, tanpa tool brute force |
| `skills/automation-recon-scan` | Rantai subfinder, httpx, katana, nuclei, parser temuan |
| `skills/report-writing` | Laporan siap kirim, langkah reproduksi, dampak, perbaikan |
| `skills/scope-reading` | Membaca scope HackerOne, Bugcrowd, Intigriti, dan memilih program |
| `templates/bug-report.md` | Template laporan bug bounty siap isi |
| `examples/lab/lab.py` | Lab lokal Python tanpa dependensi, XSS, IDOR, SSRF, dan login demo |
| `examples/templates/lab-reflected-xss.yaml` | Template nuclei untuk lab repo ini |
| `examples/scripts/parse-findings.py` | Parser JSONL nuclei jadi daftar temuan Markdown |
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
