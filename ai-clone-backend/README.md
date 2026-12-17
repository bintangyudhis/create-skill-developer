# ai-clone-backend

Skill meniru sistem backend dan fitur: analisis API dan perilaku fitur dari spesifikasi publik, rancang skema database dari perilaku yang diamati, rancang endpoint, auth, dan queue yang setara fungsinya, lalu uji dengan tes kontrak. Semua contoh di repo ini memakai sistem contoh milik sendiri, bukan layanan orang lain.

Dikurasi Yudhis (bintangyudhis). Lihat `CURATION.md` untuk skor dan bukti tiap sumber.

## Batas etika, baca dulu

Skill ini hanya untuk rekayasa dari spesifikasi publik (dokumentasi resmi, OpenAPI, API publik) atau sistem milik sendiri. Dilarang mencuri kode atau data pihak lain, dilarang mengkloning layanan untuk menipu pengguna, dan dilarang mengambil data pengguna lain. Hanya analisis API publik berlisensi terbuka atau sistem contoh buatan sendiri. Aturan lengkap ada di `SCOPE-AND-ETHICS.md` dan diulang di tiap skill yang relevan. Bila ragu apakah sebuah referensi boleh dipakai, jangan dipakai.

## Mulai dalam 5 menit

1. Salin skill yang kamu butuhkan ke folder skill agenmu. Contoh Claude Code:

```bash
mkdir -p ~/.claude/skills
cp -r skills/api-behavior-analysis ~/.claude/skills/
cp -r skills/database-schema-design ~/.claude/skills/
cp -r skills/endpoint-auth-queue-design ~/.claude/skills/
cp -r skills/contract-testing ~/.claude/skills/
```

Untuk Cursor, salin ke `.cursor/rules/` di proyekmu. Detail lengkap ada di `setup.md`.

2. Jalankan server contoh di repo ini dan tes kontraknya:

```bash
python3 examples/bookstore-api/server.py &
python3 examples/bookstore-api/contract-test.py
```

Hasil di VM ini: 14 tes kontrak lolos, 0 gagal. Server contoh memakai SQLite di memori dan pustaka standar Python saja. Lihat `examples/bookstore-api/README.md` dan `TESTED.md`.

3. Periksa spesifikasi OpenAPI contoh dengan skrip validasi:

```bash
python3 examples/scripts/validate-openapi.py examples/bookstore-api/openapi.yaml
```

Hasil di VM ini: 6 endpoint, 5 skema, 0 kesalahan struktur. Lihat `TESTED.md`.

4. Sebelum meniru backend apa pun, isi `templates/endpoint-spec.md` dan `templates/db-migration-plan.md` apa adanya.

## Isi repo

| Folder | Isi |
|---|---|
| `skills/api-behavior-analysis` | Analisis API dan perilaku fitur dari dokumentasi resmi, OpenAPI, atau traffic milik sendiri |
| `skills/database-schema-design` | Rancang skema database dari perilaku fitur yang diamati |
| `skills/endpoint-auth-queue-design` | Rancang endpoint, auth, dan queue yang setara fungsinya |
| `skills/contract-testing` | Tes kontrak: samakan perilaku tiruan dengan spesifikasi |
| `templates/architecture.md` | Template arsitektur backend |
| `templates/endpoint-spec.md` | Template spesifikasi endpoint |
| `templates/db-migration-plan.md` | Template rencana migrasi database |
| `mcp/supabase-mcp.md` | Konfigurasi MCP Supabase terverifikasi |
| `examples/bookstore-api/` | API toko buku contoh milik sendiri: OpenAPI, skema SQL, server, tes kontrak |
| `examples/scripts/` | Skrip `validate-openapi.py` |
| `SCOPE-AND-ETHICS.md` | Batas etika dan ruang lingkup yang mengikat repo ini |
| `CURATION.md` | Skor tiap sumber: stars, lisensi, aktivitas, hasil baca kode |
| `TESTED.md` | Hasil tes yang benar-benar dijalankan di VM ini |

## Aturan yang mengikat repo ini

- Jangan salin buta. Sumber luar dirujuk lewat link dan commit hash terpin di `CURATION.md`.
- Jangan meniru layanan nyata untuk menipu pengguna. Sistem contoh di repo ini adalah satu-satunya target contoh.
- Jangan sertakan data pengguna lain, token, atau kunci di hasil tiruan.
- Hasil tiruan wajib lolos tes kontrak sebelum dipakai. Lihat skill `contract-testing`.
- Spesifikasi endpoint dan rencana migrasi wajib ditulis sebelum kode. Lihat `templates/`.

## Lisensi

Karya sendiri di repo ini memakai lisensi MIT, lihat `LICENSE`. Sumber luar tetap memakai lisensi dan atribusi aslinya, lihat `CURATION.md`.
