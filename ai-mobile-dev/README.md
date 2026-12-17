# ai-mobile-dev

Setup AI, skill arsitektur dan UI mobile, MCP emulator dan build, dan alur PRD ke rilis Play Store untuk proyek Android dan lintas platform.

Dikurasi Yudhis (bintangyudhis). Semua skill di sini ditulis dari dokumentasi resmi dan sumber open source terverifikasi. Lihat `CURATION.md` untuk skor dan bukti tiap sumber.

## Mulai dalam 5 menit

1. Pasang Claude Code atau Cursor. Lihat `skills/setup-ai-mobile/SKILL.md`.
2. Salin satu skill ke folder skill agenmu. Contoh Claude Code:

```bash
mkdir -p ~/.claude/skills
cp -r skills/mobile-architecture ~/.claude/skills/
cp -r skills/mobile-testing ~/.claude/skills/
```

3. Buka proyek mobilemu, lalu panggil skillnya. Contoh perintah:

```text
Pakai skill mobile-architecture untuk merancang modul data aplikasi catatan ini.
```

4. Untuk proyek baru, mulai dari `templates/prd-mobile.md`, isi, lalu ikuti `skills/prd-to-mobile-app/SKILL.md`.

## Isi repo

| Folder | Isi |
|---|---|
| `skills/setup-ai-mobile` | Pasang skill ke Claude Code dan Cursor, struktur folder Android, Flutter, dan React Native, perintah awal |
| `skills/mobile-architecture` | MVVM dan clean architecture, state management, navigasi, data layer |
| `skills/mobile-testing` | Tes unit, tes UI, dan screenshot test |
| `skills/mobile-ui-quality` | UI Compose dan Flutter yang tidak generik: palet, tipografi, layout, komponen |
| `skills/prd-to-mobile-app` | PRD mobile ke rencana modul dan layar |
| `skills/release-play-store` | Rilis ke Play Store: internal testing, review, rollout, checklist performa |
| `mcp/` | Konfigurasi MCP terverifikasi: mobile-mcp, android-pilot, gradle-mcp, marionette, agent-device, context7 |
| `templates/prd-mobile.md` | Template PRD proyek mobile |
| `templates/checklist.md` | Checklist performa, ukuran APK, aksesibilitas, dan baterai |
| `CURATION.md` | Tabel skor tiap sumber: stars, lisensi, aktivitas, hasil baca kode |
| `TESTED.md` | Hasil tes setup yang benar-benar dijalankan |

## Pilih stack dulu

| Kebutuhan | Pilihan |
|---|---|
| Satu platform Android saja, performa dan API Android penuh | Kotlin dan Jetpack Compose |
| Satu kode untuk Android dan iOS, UI kustom | Flutter |
| Satu kode untuk Android dan iOS, tim sudah kuat React | React Native |

Skill di repo ini tidak memihak satu stack. Tiap skill menyebut bagian yang hanya berlaku untuk satu stack.

## Aturan tulisan repo ini

Tanpa em dash, tanpa en dash, semicolon seminimal mungkin, tanpa emoji, bahasa lugas. Dokumen utama Bahasa Indonesia. SKILL.md boleh campur istilah Inggris yang lazim.

## Lisensi dan atribusi

Karya sendiri di repo ini memakai lisensi MIT, lihat `LICENSE`. Sumber luar memakai lisensi dan atribusi aslinya, lihat `CURATION.md`. Kode contoh yang diambil dari Now in Android memakai lisensi Apache 2.0 dan menyebut sumbernya.
