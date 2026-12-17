# Create Skill Developer

Kumpulan skill dan MCP server siap pakai untuk AI agent coding, dikurasi dari sumber open source terverifikasi, dalam satu repo. Setiap area skill adalah satu folder. Di dalam folder ada `README.md`, `CURATION.md` (sumber dan skor kurasi), `TESTED.md` (hasil tes yang benar-benar dijalankan), `LICENSE`, folder `skills/`, folder `mcp/`, dan contoh.

Dikurasi Yudhis (bintangyudhis). Total isi repo ini: 16 area skill, 95 skill, dan 28 MCP tercatat. Jumlah MCP ai-bug-hunting tidak dicatat di data sumber, jadi tidak masuk hitungan 28.

Aturan kurasi tiap folder: sumber diverifikasi hidup, lisensi jelas, dan diperbarui kurang dari 12 bulan. Tidak ada salin buta, sumber ditautkan dengan atribusi asli. Hasil tes yang benar-benar dijalankan dicatat di `TESTED.md` tiap folder, sisanya ditulis `untested` apa adanya.

## Daftar area skill

| # | Folder | Fungsi | Skill / MCP | Status tes | Masalah terbuka |
|---|--------|--------|-------------|------------|-----------------|
| 1 | [ai-web-dev](ai-web-dev/) | Skill web dev | 6 skill, 5 MCP | Selesai, lihat `ai-web-dev/TESTED.md` | Deploy MCP tidak ada (vercel/mcp dan supabase-mcp 404) |
| 2 | [ai-mobile-dev](ai-mobile-dev/) | Skill mobile dev | 6 skill, 6 MCP | Selesai, lihat `ai-mobile-dev/TESTED.md` | gradle-mcp repo kecil, 70 stars |
| 3 | [ai-security-defensive](ai-security-defensive/) | Skill keamanan defensif | 7 skill, 1 MCP | Selesai, lihat `ai-security-defensive/TESTED.md` | Token palsu fixture sengaja terdeteksi gitleaks |
| 4 | [ai-security-offensive](ai-security-offensive/) | Skill keamanan ofensif | 7 skill, 0 MCP | Selesai, lihat `ai-security-offensive/TESTED.md` | Perintah tool dan contoh DVWA/Juice Shop perlu uji nyata di mesin dengan Docker |
| 5 | [ai-bug-hunting](ai-bug-hunting/) | Skill bug hunting | 8 skill | Selesai, lihat `ai-bug-hunting/TESTED.md` | Tidak ada yang memblokir |
| 6 | [ai-video-editing](ai-video-editing/) | Skill edit video | 9 skill, 0 MCP | Selesai, lihat `ai-video-editing/TESTED.md` | Lisensi FFmpeg dan Remotion NOASSERTION di API |
| 7 | [ai-clone-ui](ai-clone-ui/) | Skill clone UI | 6 skill, 3 MCP | Selesai, lihat `ai-clone-ui/TESTED.md` | Verifikasi visual browser nyata belum bisa dari VM |
| 8 | [ai-clone-backend](ai-clone-backend/) | Skill clone backend | 4 skill, 1 MCP | Selesai, lihat `ai-clone-backend/TESTED.md` | PUT belum masuk tes kontrak otomatis, queue email hanya dirancang |
| 9 | [ai-clipper](ai-clipper/) | Skill clipper video | 6 skill, 3 MCP | Selesai, lihat `ai-clipper/TESTED.md` | Untested tercatat di TESTED.md |
| 10 | [ai-no-slop](ai-no-slop/) | Skill anti AI slop | 6 skill, 0 MCP | Selesai, lihat `ai-no-slop/TESTED.md` | Skrip pemeriksa memeriksa kata, bukan konteks |
| 11 | [ai-devops](ai-devops/) | Skill DevOps | 5 skill, 2 MCP | Selesai, lihat `ai-devops/TESTED.md` | Terraform hanya referensi (BSL 1.1), contoh IaC memakai OpenTofu |
| 12 | [ai-data-ml](ai-data-ml/) | Skill data dan ML | 5 skill, 3 MCP | Selesai, lihat `ai-data-ml/TESTED.md` | pip install --user ditolak PEP 668, tes jalan di virtualenv ~/.venvs/ml-test |
| 13 | [ai-testing-qa](ai-testing-qa/) | Skill testing dan QA | 5 skill, 1 MCP | Selesai, lihat `ai-testing-qa/TESTED.md` | npm install gagal di VM, repo tanpa node_modules dan package-lock.json |
| 14 | [ai-research-docs](ai-research-docs/) | Skill riset dan dokumen | 5 skill, 2 MCP | Selesai, lihat `ai-research-docs/TESTED.md` | OpenAlex dan Semantic Scholar HTTP 429, butuh kunci API gratis sendiri |
| 15 | [ai-automation](ai-automation/) | Skill otomasi | 5 skill, 1 MCP | Selesai, lihat `ai-automation/TESTED.md` | .html masuk folder Lainnya di rapikan.py |
| 16 | [ai-design-assets](ai-design-assets/) | Skill aset desain | 5 skill, 0 MCP | Selesai, lihat `ai-design-assets/TESTED.md` | Squoosh hanya ditautkan sebagai alat web |

## Belum masuk repo ini

Dua area skill masih tertunda dan belum ada di repo ini:

| Folder | Fungsi | Skill / MCP | Status |
|--------|--------|-------------|--------|
| ai-database | Skill database | 5 skill, 2 MCP | Konten selesai dan dites lokal, commit dan push tertunda karena sistem memunculkan pemberitahuan risiko eksekusi dan meminta konfirmasi pengguna |
| ai-agent-setup | Skill setup AI agent | 5 skill, 1 MCP | Sama seperti ai-database, konten selesai dan dites lokal, belum di-commit |

Keduanya ditambahkan ke repo ini setelah persetujuan Yudhis. Begitu masuk, total repo ini menjadi 18 area skill, 105 skill, dan 31 MCP tercatat.

## Cara memasang skill

### Claude Code

1. Clone repo ini:

```bash
git clone https://github.com/bintangyudhis/create-skill-developer
```

2. Buat folder skill lokal bila belum ada, lalu salin folder skill yang dipilih:

```bash
mkdir -p ~/.claude/skills
cp -r create-skill-developer/ai-web-dev/skills/<nama-skill> ~/.claude/skills/
```

Ganti `<nama-skill>` dengan nama folder skill di area itu. Daftar nama skill ada di README tiap folder.

3. Tutup lalu buka lagi Claude Code, atau jalankan `/skills` untuk memeriksa skill sudah terbaca.

### Cursor

1. Clone repo ini seperti di atas.
2. Salin isi skill ke `.cursor/rules/` di proyekmu:

```bash
mkdir -p .cursor/rules
cp -r create-skill-developer/ai-web-dev/skills/<nama-skill> .cursor/rules/
```

3. Buka Cursor dan periksa rules sudah terbaca di proyek itu.

### Cara memasang MCP

1. Baca `mcp/README.md` di folder area skill yang bersangkutan. Di sana tertulis perintah pasang dan kebutuhan tiap MCP server.
2. Bentuk umum perintah pasang di Claude Code:

```bash
claude mcp add <nama-mcp> -- <perintah-server> <argumen>
```

Ganti `<nama-mcp>`, `<perintah-server>`, dan `<argumen>` dengan nilai dari `mcp/README.md` folder itu. Jangan menebak nilai dari folder lain.
3. Periksa server terpasang dengan:

```bash
claude mcp list
```

Catatan jujur: perintah `claude mcp add` masih `untested` di sebagian besar folder. Lihat `TESTED.md` tiap folder sebelum mengandalkan MCP itu.

## Atribusi dan lisensi

Repo ini memakai lisensi MIT, lihat `LICENSE`. Skill dan MCP di tiap folder tetap milik pembuat aslinya, atribusi dan tautan sumber ada di `CURATION.md` tiap folder. Jangan memakai skill ofensif di luar sistem yang kamu miliki izin tertulis untuk mengujinya. Folder keamanan ofensif dan bug hunting wajib membaca `SCOPE-AND-ETHICS.md` di folder itu sebelum dipakai.

## Kontribusi dan rencana

Cara mengusulkan area skill baru ada di `CONTRIBUTING.md`. Alasan tiap area dibangun dan rencana berikut ada di `ROADMAP.md`.
