# Kurasi Sumber

Semua sumber dicek langsung lewat API GitHub pada 2026-12-13. Syarat lolos: repo ada, URL valid, tidak archived, ada lisensi, update terakhir kurang dari 12 bulan. Pengecualian dicatat apa adanya di bawah.

## Tabel skor tool

| Sumber | Stars | Lisensi | Aktivitas commit | Commit terpin | Dokumentasi dan issue | Hasil baca kode |
|---|---|---|---|---|---|---|
| projectdiscovery/nuclei | 33730 | MIT | Push terakhir 11 Des 2026 | `556c98fcba39` (11 Des 2026) | README dan docs lengkap | Scanner template Go. Tidak ada kode mencurigakan pada daftar file dan README. |
| projectdiscovery/nuclei-templates | 13541 | MIT | Push terakhir 12 Des 2026 | `e52524ebccaa` (12 Des 2026) | README dan docs lengkap | Kumpulan template scan komunitas. Tidak ada kode mencurigakan pada daftar file. |
| projectdiscovery/subfinder | 14964 | MIT | Push terakhir 11 Des 2026 | `f0f5dc835cd6` (11 Des 2026) | README dan docs lengkap | Enumerasi subdomain Go. Tidak ada kode mencurigakan pada daftar file. |
| projectdiscovery/httpx | 10735 | MIT | Push terakhir 11 Des 2026 | `ed4315d7f1d1` (11 Des 2026) | README dan docs lengkap | Probe HTTP Go. Tidak ada kode mencurigakan pada daftar file. |
| ffuf/ffuf | 17207 | MIT | Push terakhir 26 Sep 2026 | `8d65e0373e5f` (26 Sep 2026) | README dan docs lengkap | Fuzzer web Go. Tidak ada kode mencurigakan pada daftar file. |
| zaproxy/zaproxy | 16430 | Apache-2.0 | Push terakhir 10 Des 2026 | `e2975f5376cf` (10 Des 2026) | README, wiki, dan panduan lengkap | Proyek Java besar milik OWASP. Tidak ada kode mencurigakan pada daftar file dan README. |

## Tabel skor target latihan dan referensi

| Sumber | Stars | Lisensi | Aktivitas commit | Commit terpin | Catatan |
|---|---|---|---|---|---|
| juice-shop/juice-shop | 14744 | MIT | Push terakhir 8 Des 2026 | `9fdb1f8f09d1` (8 Des 2026) | Aplikasi latihan OWASP Juice Shop. Dijalankan lokal di mesin sendiri. |
| digininja/DVWA | 14164 | GPL-3.0 | Push terakhir 11 Des 2026 | `5c41a21910ff` (11 Des 2026) | Aplikasi latihan Damn Vulnerable Web Application. Dijalankan lokal di mesin sendiri. Lisensi GPL dicatat, dipakai sebagai aplikasi latihan, bukan sebagai pustaka. |
| OWASP/wstg | 10654 | CC-BY-SA-4.0 | Push terakhir 12 Des 2026 | `f6ced7661d42` (12 Des 2026) | Panduan pengujian keamanan web. Dokumen, bukan kode. |
| OWASP/CheatSheetSeries | 34442 | CC-BY-SA-4.0 | Push terakhir 12 Des 2026 | `0b9504fefdb5` (12 Des 2026) | Panduan praktis per topik. Dokumen, bukan kode. |
| OWASP/ASVS | 3888 | CC-BY-SA-4.0 | Push terakhir 8 Des 2026 | `55c2dab2cbfc` (8 Des 2026) | Standar verifikasi keamanan aplikasi. Dokumen, bukan kode. |
| OWASP/Top10 | 6717 | NOASSERTION di API GitHub | Push terakhir 24 Sep 2026 | `3a31f35346c3` (24 Sep 2026) | Lisensi tidak tercantum di API, jadi daftar Top 10 dipakai sebagai rujukan saja, bukan salinan repo. |

## Sumber yang dibuang

| Sumber | Alasan |
|---|---|
| `vanhauser-thc/thc-hydra` | Repo sudah archived. Tool brute force tidak dipakai di repo ini. Skill `auth-bypass` membuktikan kelemahan auth secara manual. |
| `PortSwigger/web-security-academy` | Repo tidak ditemukan di API GitHub (404). Tidak dipakai. |
| `sqlmapproject/sqlmap` | Aktif dan 39217 stars, push terakhir 9 Des 2026, tapi lisensi tercatat NOASSERTION di API GitHub. Tidak dipakai sebagai sumber terverifikasi. Skill `web-vuln-sqli` memakai uji manual dari OWASP WSTG. |
| `nmap/nmap` | Aktif dan 14247 stars, push terakhir 6 Des 2026, tapi lisensi tercatat NOASSERTION di API GitHub. Tidak dipakai sebagai sumber terverifikasi. Recon di repo ini memakai subfinder, httpx, dan ffuf. |
| `rapid7/metasploit-framework` | Aktif dan 39806 stars, push terakhir 12 Des 2026, tapi lisensi tercatat NOASSERTION di API GitHub. Tidak dipakai sebagai sumber terverifikasi. Repo ini tidak berisi framework eksploitasi. |
| `OJ/gobuster` | Aktif dan 14405 stars, tapi commit terbaru yang dikembalikan API (13 Jan 2026) tidak cocok dengan tanggal push terakhir (10 Des 2026). Pin tidak bisa dipastikan, jadi tidak dipakai. ffuf sudah mencakup enumerasi path. |

## Batas kurasi

Baca kode dilakukan pada struktur repo, README, dan metadata lewat API GitHub. Bukan audit baris per baris seluruh codebase. Repo besar seperti ZAP tidak mungkin diaudit penuh di sini. Bila memakai sumber ini untuk produksi, jalankan audit keamanan sendiri sebelum memberi akses ke data sensitif.

Atribusi: dikurasi Yudhis (bintangyudhis).
