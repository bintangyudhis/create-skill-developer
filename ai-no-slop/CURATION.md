# Kurasi Sumber

Semua sumber luar dicek langsung lewat API GitHub pada 2026-12-13. Syarat lolos: repo ada, URL valid, tidak archived, ada lisensi, update terakhir kurang dari 12 bulan. Pengecualian dicatat apa adanya di bawah.

## Tabel skor sumber luar

| Sumber | Stars | Lisensi | Aktivitas commit | Commit terpin | Dokumentasi dan issue | Hasil baca kode |
|---|---|---|---|---|---|---|
| miqdadbadjuber/anti-slop | 11291 | MIT | Push terakhir 6 Des 2026 | `aff9f88931fd` (6 Des 2026) | README lengkap, panduan instalasi, daftar rilis, skill inti plus 5 skill turunan | Sistem antislop inti dengan 38 aturan, 3 tier, dan Delivery Gate. Skill UI, copywriting, manusia, layout mobile, dan kode diadaptasi ke repo ini. Tidak ada kode mencurigakan pada daftar file dan README. |
| Nutlope/hallmark | 69716 | MIT | Push terakhir 11 Nov 2026 | `04977e15f3df` (11 Nov 2026) | README lengkap, referensi struktur, studi, dan audit | Aturan variasi struktur, audit, redesign, dan ekstraksi DNA desain. Diadaptasi ke skill desain di repo ini. Tidak ada kode mencurigakan pada daftar file dan README. |

## Sumber lokal Yudhis yang diadaptasi

Isi di bawah ini bukan repo luar. Skill lokal Yudhis di `~/workspace/custom-skills/` ditulis sendiri untuk Muse. Repo ini mengadaptasi isinya, bukan menyalin mentah, dengan atribusi dikurasi Yudhis (bintangyudhis).

| Sumber lokal | Dipakai di skill | Catatan |
|---|---|---|
| `antislop/SKILL.md` | `desain-anti-slop`, `tulis-anti-slop` | Sistem inti: 38 aturan, 3 tier, 3 dial, Delivery Gate. Diadaptasi dan dipadatkan, bukan disalin mentah. |
| `antislop-ui/SKILL.md` | `desain-anti-slop` | Pola visual, layout, komponen, dekorasi, dan motion. Diadaptasi dengan contoh buruk dan baik yang ditulis ulang. |
| `antislop-copywriting/SKILL.md` | `tulis-anti-slop` | Pola nada, klaim, atribusi, dan kebersihan Markdown. Diadaptasi dengan contoh buruk dan baik yang ditulis ulang. |
| `antislop-human/SKILL.md` | `desain-anti-slop` | Kontras, keyboard, fokus, dan state. Diadaptasi ke Pola 7 dan 8. |
| `antislop-layoutmobile/SKILL.md` | `desain-anti-slop` | Breakpoint, skala, grid, overflow, dan target ketuk. Diadaptasi ke Pola 8. |
| `antislop-code/SKILL.md` | `kode-anti-slop` | Komentar dekoratif, komentar yang mengulang kode, dan komentar yang layak dipertahankan. Diadaptasi dengan contoh kode yang ditulis ulang. |
| `hallmark/SKILL.md` | `desain-anti-slop` | Variasi struktur dan audit desain. Diadaptasi ke bagian variasi struktur. |
| `kill-ai-slop/SKILL.md` | `desain-anti-slop`, `tulis-anti-slop` | Katalog 35 tell dan alur pindai, triage, lapor, perbaiki. Dipakai sebagai cek silang pola, bukan disalin. |
| `laporan_anti_slop/SKILL.md` | `laporan-anti-slop` | Bukti dulu, angka terverifikasi, bedakan selesai, berjalan, gagal. Diadaptasi hampir utuh karena sudah ringkas, dengan contoh laporan yang ditulis ulang. |
| `gerbang_kualitas_kode/SKILL.md` | `kode-anti-slop` | Baca sebelum menulis, uji sebelum commit, commit dengan disiplin. Diadaptasi ke gerbang sebelum commit. |
| `prompt_gambar_anti_slop/SKILL.md` | `prompt-gambar-anti-slop` | Prompt konkret, daftar larangan, periksa hasil. Diadaptasi hampir utuh karena sudah ringkas. |

## Sumber yang dibuang

| Sumber | Alasan |
|---|---|
| `anthropics/claude-cookbook` | API GitHub mengembalikan 404 pada 13 Des 2026. Repo tidak ada atau tidak publik. Tidak dipakai. |
| `anthropics/claude-code` | API GitHub tidak mencatat lisensi apa pun dan repo tidak punya berkas LICENSE pada 13 Des 2026. Tidak dipakai sebagai sumber terpin karena lisensi tidak jelas, walau repo aktif dengan 159067 stars. |

## Catatan lisensi

- Kedua sumber luar berlisensi MIT. Repo ini hanya mengadaptasi aturan dan teks panduannya, bukan menyalin kode. Atribusi dipertahankan di README dan di tabel ini.
- Karya asli di repo ini, termasuk keenam skill, checklist, contoh review, dan skrip pemeriksa, berlisensi MIT atas nama Bintang Yudhistira. Lihat `LICENSE`.

## Batas kurasi

Baca kode dilakukan pada struktur repo, README, dan metadata lewat API GitHub. Bukan audit baris per baris seluruh codebase. Bila memakai sumber ini untuk produksi, jalankan audit keamanan sendiri sebelum memberi akses ke data sensitif.

Atribusi: dikurasi Yudhis (bintangyudhis).
