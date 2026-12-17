---
name: riset-web
description: "Mencari sumber yang bisa dipercaya di web, menilai kredibilitas sumber, dan mencatat sumber dengan benar. Pakai saat pengguna minta riset topik, mencari pustaka untuk tugas atau makalah, memeriksa kebenaran klaim, atau mengumpulkan referensi sebelum menulis."
---

# Riset Web

Sumber: `assafelovic/gpt-researcher` (Apache-2.0, commit `38bfe6814ef4`), `tavily-ai/tavily-mcp` (MIT, commit `a65282ee41f1`), `exa-labs/exa-mcp-server` (MIT, commit `54b04a646d08`), `mendableai/firecrawl` (AGPL-3.0, commit `97f726cb4723`). Detail skor ada di `CURATION.md`.

## 1. Mulai dari pertanyaan, bukan dari kata kunci

Tulis pertanyaan riset dalam satu kalimat sebelum membuka mesin pencari.
"Bagaimana cara kerja ringkasan ekstraktif?" lebih baik daripada
"ringkasan otomatis" karena pertanyaan menentukan apa yang dicari dan
kapan pencarian selesai. Bila jawaban sudah menjawab pertanyaan itu,
berhenti. Riset yang tidak punya pertanyaan selesai akan terus melebar.

Contoh nyata dari repo ini, `examples/riset-web/cari-pustaka.py`:

```bash
python3 examples/riset-web/cari-pustaka.py "large language model summarization"
```

Hasil yang benar: 5 hasil dari API Crossref, antara lain "REFLEX:
Reference-Free Evaluation of Log Summarization via Large Language Model
Judgment" oleh Priyanka Mudgal (2025), DOI
10.36227/techrxiv.176300590.07064505/v1. Angka lengkap ada di `TESTED.md`.

## 2. Cari di tempat yang tepat untuk jenis sumbernya

Tidak semua sumber dicari dengan cara yang sama. Pakai jalur ini:

- Artikel ilmiah: Crossref, OpenAlex, Semantic Scholar. Crossref tidak
  butuh kunci dan teruji jalan di VM ini. OpenAlex dan Semantic Scholar
  punya kunci gratis sendiri, dan tanpa kunci keduanya berbagi jatah
  harian dengan semua pengguna satu IP. Di VM ini keduanya mengembalikan
  429 karena jatah IP bersama habis, jadi pakai kunci gratis sendiri.
- Halaman web umum: Tavily atau Exa lewat MCP, lihat `mcp/tavily-mcp.md`
  dan `mcp/exa-mcp.md`. Keduanya memberi jawaban dengan sumber, bukan
  hanya daftar tautan.
- Halaman yang butuh dibaca penuh: Firecrawl mengubah halaman web
  menjadi Markdown yang bersih. Firecrawl berlisensi AGPL-3.0, jadi
  repo ini hanya menautkannya tanpa menyalin kodenya.
- Riset mendalam otomatis: GPT Researcher menjalankan agen riset yang
  merencanakan pertanyaan, mencari, dan menyusun laporan dengan sumber.
  Pakai ini untuk laporan panjang, bukan untuk satu pertanyaan kecil.

## 3. Nilai kredibilitas dengan empat pertanyaan

Jangan percaya sumber hanya karena muncul di hasil pencarian pertama.
Tanyakan empat hal ini pada tiap sumber sebelum dipakai:

1. Siapa penulisnya dan apa keahliannya di topik ini.
2. Kapan diterbitkan dan apakah masih berlaku untuk pertanyaanmu.
3. Dari mana datanya dan apakah datanya bisa diperiksa orang lain.
4. Apakah sumber ini punya kepentingan, misalnya menjual produk yang
   sedang dibahas.

Sumber yang gagal di dua pertanyaan atau lebih tidak dipakai sebagai
bukti utama. Sumber itu boleh dicatat sebagai pendapat, bukan fakta.

## 4. Catat sumber saat menemukan, bukan di akhir

Tiap sumber dicatat begitu ditemukan, dengan judul, penulis, tahun,
dan tautan atau DOI. Menunda pencatatan adalah penyebab paling umum
sumber hilang dan kutipan salah. Format pencatatan awal boleh bebas,
tetapi harus lengkap. Pemformatan ke gaya sitasi APA atau IEEE dilakukan
di akhir dengan skill sitasi, bukan saat riset.

Contoh catatan yang cukup:

```text
Mudgal, P. (2025). REFLEX: Reference-Free Evaluation of Log
Summarization via Large Language Model Judgment.
DOI: 10.36227/techrxiv.176300590.07064505/v1
Dipakai untuk: evaluasi ringkasan tanpa referensi.
```

## 5. Pisahkan fakta, pendapat, dan klaim yang belum terbukti

Saat menulis hasil riset, beri label pada tiap klaim. Fakta adalah
klaim yang didukung data yang bisa diperiksa. Pendapat adalah penilaian
penulis sumber. Klaim yang belum terbukti adalah klaim tanpa data atau
dengan data yang tidak bisa diakses. Label ini mencegah pendapat satu
penulis berubah menjadi fakta di tulisanmu.

## 6. Batas alat

GPT Researcher, Tavily MCP, dan Exa MCP butuh kunci API berbayar atau
jatah gratis dari penyedianya. Perintah `claude mcp add` untuk keduanya
masih untested di VM ini karena tidak ada kunci API. Firecrawl versi
self-host butuh Docker yang tidak ada di VM ini. Yang teruji jalan di
VM ini adalah pencarian Crossref tanpa kunci dan konversi dokumen lokal
dengan MarkItDown, lihat `TESTED.md`.
