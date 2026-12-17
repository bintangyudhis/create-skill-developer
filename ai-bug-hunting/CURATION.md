# Kurasi Sumber

Semua sumber dicek langsung lewat API GitHub pada 2026-12-13, kecuali halaman platform bounty yang dicek lewat HTTP langsung. Syarat lolos: repo ada, URL valid, tidak archived, ada lisensi, update terakhir kurang dari 12 bulan. Pengecualian dicatat apa adanya di bawah.

## Tabel skor tool

| Sumber | Stars | Lisensi | Aktivitas commit | Commit terpin | Dokumentasi dan issue | Hasil baca kode |
|---|---|---|---|---|---|---|
| projectdiscovery/subfinder | 14964 | MIT | Push terakhir 11 Des 2026 | `f0f5dc835cd6` (11 Des 2026) | README dan docs lengkap | Enumerasi subdomain Go. Tidak ada kode mencurigakan pada daftar file dan README. |
| projectdiscovery/httpx | 10735 | MIT | Push terakhir 11 Des 2026 | `ed4315d7f1d1` (11 Des 2026) | README dan docs lengkap | Probe HTTP Go. Diuji nyata ke lab lokal, lihat TESTED.md. Tidak ada kode mencurigakan pada daftar file. |
| projectdiscovery/katana | 17985 | MIT | Push terakhir 12 Des 2026 | `279bfaad37f9` (12 Des 2026) | README dan docs lengkap | Crawler web Go. Tidak ada kode mencurigakan pada daftar file dan README. |
| projectdiscovery/dnsx | 2940 | MIT | Push terakhir 12 Des 2026 | `0f0461636e7f` (12 Des 2026) | README dan docs lengkap | Tool DNS Go. Tidak ada kode mencurigakan pada daftar file dan README. |
| projectdiscovery/naabu | 6449 | MIT | Push terakhir 11 Des 2026 | `1ec870b13e2b` (11 Des 2026) | README dan docs lengkap | Pemindai port Go. Dipakai hanya bila program mengizinkan. Tidak ada kode mencurigakan pada daftar file. |
| projectdiscovery/nuclei | 33730 | MIT | Push terakhir 11 Des 2026 | `556c98fcba39` (11 Des 2026) | README dan docs lengkap | Scanner template Go. Diuji nyata ke lab lokal, lihat TESTED.md. Tidak ada kode mencurigakan pada daftar file dan README. |
| projectdiscovery/nuclei-templates | 13541 | MIT | Push terakhir 12 Des 2026 | `e52524ebccaa` (12 Des 2026) | README dan docs lengkap | Kumpulan template scan komunitas. Tidak ada kode mencurigakan pada daftar file. |
| ffuf/ffuf | 17207 | MIT | Push terakhir 26 Sep 2026 | `8d65e0373e5f` (26 Sep 2026) | README dan docs lengkap | Fuzzer web Go. Tidak ada kode mencurigakan pada daftar file. |
| lc/gau | 5215 | MIT | Push terakhir 12 Okt 2026 | `4eabace30987` (12 Okt 2026) | README lengkap | Pengumpul URL dari arsip publik, Go. Tidak ada kode mencurigakan pada daftar file. |
| hahwul/dalfox | 5452 | MIT | Push terakhir 12 Des 2026 | `b3d5b8d24cab` (12 Des 2026) | README dan docs lengkap | Scanner XSS Go. Tidak ada kode mencurigakan pada daftar file dan README. |
| zaproxy/zaproxy | 16430 | Apache-2.0 | Push terakhir 10 Des 2026 | `e2975f5376cf` (10 Des 2026) | README, wiki, dan panduan lengkap | Proyek Java besar milik OWASP. Tidak ada kode mencurigakan pada daftar file dan README. |

## Tabel skor referensi

| Sumber | Stars | Lisensi | Aktivitas commit | Commit terpin | Catatan |
|---|---|---|---|---|---|
| OWASP/wstg | 10654 | CC-BY-SA-4.0 | Push terakhir 12 Des 2026 | `f6ced7661d42` (12 Des 2026) | Panduan pengujian keamanan web. Dokumen, bukan kode. |
| OWASP/CheatSheetSeries | 34442 | CC-BY-SA-4.0 | Push terakhir 12 Des 2026 | `0b9504fefdb5` (12 Des 2026) | Panduan praktis per topik. Dokumen, bukan kode. |
| juice-shop/juice-shop | 14744 | MIT | Push terakhir 8 Des 2026 | `9fdb1f8f09d1` (8 Des 2026) | Aplikasi latihan OWASP Juice Shop. Dijalankan lokal di mesin sendiri. |
| digininja/DVWA | 14164 | GPL-3.0 | Push terakhir 11 Des 2026 | `5c41a21910ff` (11 Des 2026) | Aplikasi latihan Damn Vulnerable Web Application. Dijalankan lokal di mesin sendiri. Lisensi GPL dicatat, dipakai sebagai aplikasi latihan, bukan sebagai pustaka. |

## Tabel skor platform bounty

| Sumber | Cek | Catatan |
|---|---|---|
| HackerOne, https://www.hackerone.com/ | HTTP 200 pada 2026-12-13 | Platform bug bounty. Dokumen di https://docs.hackerone.com/ membalas redirect, halaman hidup. |
| Bugcrowd, https://www.bugcrowd.com/ | HTTP 200 pada 2026-12-13 | Platform bug bounty. Dokumen di https://docs.bugcrowd.com/ membalas 200. |
| Intigriti, https://www.intigriti.com/ | HTTP 200 pada 2026-12-13 | Platform bug bounty. Dokumen di https://kb.intigriti.com/ membalas redirect, halaman hidup. |

Platform bounty bukan repo GitHub, jadi tidak ada stars, lisensi, atau commit terpin. Isi scope selalu dibaca di halaman program itu sendiri.

## Sumber yang dibuang

| Sumber | Alasan |
|---|---|
| `OWASP/Amass` | Aktif dan 15625 stars, push terakhir 12 Des 2026, tapi lisensi tercatat NOASSERTION di API GitHub. Tidak dipakai sebagai sumber terverifikasi. Recon di repo ini memakai subfinder dan dnsx. |
| `s0md3v/Arjun` | Lisensi AGPL-3.0 dan push terakhir 20 Feb 2025, lebih dari 12 bulan. Tidak dipakai. Penemuan parameter dicakup ffuf dan katana. |
| `tomnomnom/waybackurls` | Tanpa lisensi di API GitHub dan push terakhir 1 Mei 2024. Tidak dipakai. Pengumpul URL arsip dicakup gau. |
| `hackerone/hackerone-client` | Repo tidak ditemukan di API GitHub (404). Tidak dipakai. Platform HackerOne dirujuk lewat situs resminya. |
| `vanhauser-thc/thc-hydra` | Repo sudah archived. Tool brute force tidak dipakai di repo ini. Skill `vuln-auth-bypass` membuktikan kelemahan auth secara manual. |
| `sqlmapproject/sqlmap` | Aktif dan 39217 stars, push terakhir 9 Des 2026, tapi lisensi tercatat NOASSERTION di API GitHub. Tidak dipakai sebagai sumber terverifikasi. |
| `nmap/nmap` | Aktif dan 14247 stars, push terakhir 6 Des 2026, tapi lisensi tercatat NOASSERTION di API GitHub. Tidak dipakai sebagai sumber terverifikasi. Pemindaian port di repo ini memakai naabu. |
| `rapid7/metasploit-framework` | Aktif dan 39806 stars, push terakhir 12 Des 2026, tapi lisensi tercatat NOASSERTION di API GitHub. Tidak dipakai sebagai sumber terverifikasi. Repo ini tidak berisi framework eksploitasi. |

## Batas kurasi

Baca kode dilakukan pada struktur repo, README, dan metadata lewat API GitHub. Bukan audit baris per baris seluruh codebase. Repo besar seperti ZAP tidak mungkin diaudit penuh di sini. Bila memakai sumber ini untuk produksi, jalankan audit keamanan sendiri sebelum memberi akses ke data sensitif.

Atribusi: dikurasi Yudhis (bintangyudhis).
