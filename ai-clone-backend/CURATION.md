# Kurasi Sumber

Semua sumber dicek langsung lewat API GitHub pada 2026-12-13. Syarat lolos: repo ada, URL valid, tidak archived, ada lisensi, update terakhir kurang dari 12 bulan. Pengecualian dicatat apa adanya di bawah.

## Tabel skor tool

| Sumber | Stars | Lisensi | Aktivitas commit | Commit terpin | Dokumentasi dan issue | Hasil baca kode |
|---|---|---|---|---|---|---|
| OAI/OpenAPI-Specification | 31356 | Apache-2.0 | Push terakhir 10 Des 2026 | `4f86429f134f` (18 Okt 2026) | Spesifikasi resmi OpenAPI | Spesifikasi format OpenAPI, acuan penulisan `openapi.yaml` di repo ini. Tidak ada kode mencurigakan, ini dokumen spesifikasi. |
| swagger-api/swagger-ui | 29113 | Apache-2.0 | Push terakhir 5 Des 2026 | `3ff8bf610f65` (3 Des 2026) | README lengkap | Menampilkan dan menjelajahi berkas OpenAPI di browser. Belum diuji di VM ini. Tidak ada kode mencurigakan pada daftar file dan README. |
| OpenAPITools/openapi-generator | 26903 | Apache-2.0 | Push terakhir 10 Des 2026 | `62ebc5791019` (10 Des 2026) | Dokumentasi lengkap | Generate klien atau server stub dari berkas OpenAPI. Belum diuji di VM ini. Tidak ada kode mencurigakan pada daftar file dan README. |
| fastapi/fastapi | 105350 | MIT | Push terakhir 11 Des 2026 | `a11076c7e22a` (11 Des 2026) | Dokumentasi lengkap di fastapi.tiangolo.com | Framework Python dengan validasi otomatis dari tipe dan OpenAPI dari kode. Belum diuji di VM ini. Tidak ada kode mencurigakan pada daftar file dan README. |
| expressjs/express | 69705 | MIT | Push terakhir 1 Des 2026 | `43fca52d28a4` (2 Nov 2026) | Dokumentasi lengkap di expressjs.com | Framework Node.js minimal untuk API REST. Belum diuji di VM ini. Tidak ada kode mencurigakan pada daftar file dan README. |
| nestjs/nest | 77189 | MIT | Push terakhir 12 Des 2026 | `f4ec6fd9ff38` (12 Des 2026) | Dokumentasi lengkap di docs.nestjs.com | Framework Node.js dengan modul, guard auth, dan queue terstruktur. Belum diuji di VM ini. Tidak ada kode mencurigakan pada daftar file dan README. |
| prisma/prisma | 47822 | Apache-2.0 | Push terakhir 11 Des 2026 | `b157b8791eaa` (10 Des 2026) | Dokumentasi lengkap di prisma.io | ORM dan sistem migrasi untuk PostgreSQL, MySQL, dan SQLite. Belum diuji di VM ini. Tidak ada kode mencurigakan pada daftar file dan README. |
| drizzle-team/drizzle-orm | 36590 | Apache-2.0 | Push terakhir 12 Des 2026 | `3bcb6a27ec1f` (13 Nov 2026) | Dokumentasi lengkap di orm.drizzle.team | ORM TypeScript dengan skema sebagai kode dan migrasi SQL biasa. Belum diuji di VM ini. Tidak ada kode mencurigakan pada daftar file dan README. |
| typeorm/typeorm | 36699 | MIT | Push terakhir 4 Des 2026 | `a68efbacdfce` (3 Des 2026) | Dokumentasi lengkap di typeorm.io | ORM TypeScript dengan entity dan migrasi. Belum diuji di VM ini. Tidak ada kode mencurigakan pada daftar file dan README. |
| hoppscotch/hoppscotch | 81103 | MIT | Push terakhir 30 Nov 2026 | `f690151d3f26` (27 Nov 2026) | Dokumentasi lengkap di docs.hoppscotch.io | Klien API open source untuk mengirim request dan menyimpan koleksi. Belum diuji di VM ini. Tidak ada kode mencurigakan pada daftar file dan README. |
| usebruno/bruno | 48857 | MIT | Push terakhir 11 Des 2026 | `9c3f52428c13` (11 Des 2026) | Dokumentasi lengkap di docs.usebruno.com | Klien API offline first, koleksi disimpan sebagai berkas. Belum diuji di VM ini. Tidak ada kode mencurigakan pada daftar file dan README. |
| schemathesis/schemathesis | 3889 | MIT | Push terakhir 12 Des 2026 | `fe4e342241cf` (12 Des 2026) | Dokumentasi lengkap di schemathesis.readthedocs.io | Tes otomatis dari berkas OpenAPI, memeriksa status code dan skema respons. Belum diuji di VM ini. Tidak ada kode mencurigakan pada daftar file dan README. |
| pact-foundation/pact | 2196 | MIT | Push terakhir 10 Des 2026 | `b68abd9a0959` (23 Okt 2026) | Dokumentasi lengkap di docs.pact.io | Tes kontrak consumer driven antara konsumen dan provider API. Belum diuji di VM ini. Tidak ada kode mencurigakan pada daftar file dan README. |
| taskforcesh/bullmq | 9673 | MIT | Push terakhir 12 Des 2026 | `3dd4fa6c3234` (12 Des 2026) | Dokumentasi lengkap di docs.bullmq.io | Queue berbasis Redis untuk Node.js, dengan percobaan ulang dan pekerjaan terjadwal. Belum diuji di VM ini. Tidak ada kode mencurigakan pada daftar file dan README. |
| ajv-validator/ajv | 14902 | MIT | Push terakhir 6 Sep 2026 | `f177fe323420` (24 Apr 2026) | Dokumentasi lengkap di ajv.js.org | Validasi JSON Schema di JavaScript. Belum diuji di VM ini. Tidak ada kode mencurigakan pada daftar file dan README. |
| python-jsonschema/jsonschema | 5011 | MIT | Push terakhir 7 Des 2026 | `c17aa6602358` (5 Des 2026) | Dokumentasi lengkap di python-jsonschema.readthedocs.io | Validasi JSON Schema di Python. Teruji nyata di VM ini: dipakai `contract-test.py` untuk memeriksa 14 respons, semua lolos. Tidak ada kode mencurigakan pada daftar file dan README. |
| supabase-community/supabase-mcp | 3055 | Apache-2.0 | Push terakhir 11 Des 2026 | `85d9d8601d7c` (10 Des 2026) | README lengkap | MCP server komunitas untuk kelola proyek Supabase dan skema Postgres. Belum diuji di VM ini, butuh token Supabase. Tidak ada kode mencurigakan pada daftar file dan README. |

## Sumber yang dibuang

| Sumber | Alasan |
|---|---|
| modelcontextprotocol/servers | Lisensi tercatat NOASSERTION di API GitHub, tidak jelas. Tidak dipakai walau stars 92791 dan aktif. |
| knex/knex | Push terakhir 26 Jun 2026, sekitar 6 bulan, masih dalam batas 12 bulan, tapi tidak dipakai karena tiga ORM di atas sudah cukup dan repo ini tidak butuh query builder keempat. |

## Batas kurasi

Baca kode dilakukan pada struktur repo, README, dan metadata lewat API GitHub. Bukan audit baris per baris seluruh codebase. Repo besar seperti FastAPI, NestJS, dan Prisma tidak mungkin diaudit penuh di sini. Bila memakai sumber ini untuk produksi, jalankan audit keamanan sendiri sebelum memberi akses ke data sensitif.

Atribusi: dikurasi Yudhis (bintangyudhis).
