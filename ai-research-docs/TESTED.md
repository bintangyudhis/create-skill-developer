# Hasil Tes

Semua tes di bawah ini benar-benar dijalankan di VM ini pada 13 Des
2026. Yang belum diuji diberi label `untested` beserta alasannya.

Lingkungan tes: Python 3.12.3, virtualenv `~/.venvs/research-test`
dengan markitdown 0.1.10 terpasang. Contoh Python lain memakai pustaka
standar saja.

## 1. Skrip pemeriksa contoh

Perintah yang dijalankan:

```bash
python3 examples/scripts/check-research-docs.py
```

Hasil: semua pemeriksaan lolos, kode keluar 0. Yang diperiksa: tanpa
em dash, en dash, dan emoji di semua berkas Markdown, LICENSE ada,
README memuat panduan 5 menit, kelima skill punya frontmatter `name`
dan `description`, dan keempat contoh Python memberi hasil yang
diharapkan. Satu kegagalan sempat terjadi saat pengembangan: LICENSE
belum ditulis sehingga satu pemeriksaan gagal. Setelah LICENSE ditulis,
semua pemeriksaan lolos.

## 2. Pencarian pustaka Crossref

Perintah yang dijalankan:

```bash
python3 examples/riset-web/cari-pustaka.py "large language model summarization"
```

Hasil: 5 hasil dengan judul, penulis, tahun, tipe, dan DOI. Hasil
pertama: "REFLEX: Reference-Free Evaluation of Log Summarization via
Large Language Model Judgment" oleh Priyanka Mudgal (2025),
posted-content, DOI 10.36227/techrxiv.176300590.07064505/v1. Hasil
ketiga: "Source Identification in Abstractive Summarization and
Characterizing the Confidence of Large Language Model-Based Automatic
Evaluation Metrics" oleh Yoshi Suhara (2024), journal-article, DOI
10.5715/jnlp.31.1382.

Dua perbaikan sempat terjadi saat pengembangan. Pertama, hasil awal
didominasi entri peer-review tanpa penulis, jadi filter tipe
ditambahkan ke journal-article, proceedings-article, dan
posted-content. Kedua, satu hasil tidak punya tanggal terbit, jadi
tahun diambil dari tanggal pembuatan sebagai cadangan. Setelah
perbaikan, kelima hasil punya penulis dan tahun.

## 3. OpenAlex dan Semantic Scholar: 429

Perintah yang dijalankan: curl ke API OpenAlex dan API Semantic
Scholar dengan query yang sama pada 13 Des 2026.

Hasil: keduanya mengembalikan HTTP 429. OpenAlex menjawab jatah harian
gratis untuk IP bersama sudah habis dan meminta kunci API gratis
sendiri. Semantic Scholar menjawab "Too Many Requests" dan menyarankan
kunci API. Karena itu contoh pencarian di repo ini memakai Crossref
yang tidak butuh kunci. OpenAlex dan Semantic Scholar tetap disebut di
skill riset-web dengan catatan butuh kunci gratis sendiri, dan status
keduanya di sini adalah `untested` untuk pemakaian berkunci.

## 4. Konversi dokumen dengan MarkItDown

Perintah yang dijalankan:

```bash
~/.venvs/research-test/bin/python -c "
from markitdown import MarkItDown
r = MarkItDown().convert('examples/ringkasan/dokumen-contoh.md')
print(len(r.text_content))"
```

Hasil: markitdown 0.1.10 terpasang lewat pip dan mengonversi dokumen
contoh menjadi 3172 karakter, isi lengkap termasuk judul. Konversi
dokumen teknis contoh juga jalan: 2122 karakter dan teks "Tabel 1"
tetap ada di hasil konversi. Yang dites baru konversi Markdown lokal.
Konversi PDF dan DOCX masih `untested` karena tidak ada berkas contoh
PDF atau DOCX di VM ini.

## 5. Perangkum ekstraktif

Perintah yang dijalankan:

```bash
python3 examples/ringkasan/ringkas.py examples/ringkasan/dokumen-contoh.md 3
```

Hasil: 33 kalimat asli menjadi 3 kalimat. Kalimat pertama dokumen
selalu dipertahankan. Satu kalimat draf mesin, yaitu "Kalimat seperti
itu membingungkan pembaca ringkasan", dibuang di ringkasan akhir
`examples/ringkasan/ringkasan.md` karena kata "seperti itu" kehilangan
rujukannya di luar paragraf aslinya. Itu batasan nyata pendekatan
ekstraktif dan didokumentasikan di skill ringkasan. Dua perbaikan
sempat terjadi saat pengembangan: kalimat yang diawali "Pertama",
"Kedua", atau "Ketiga" dikeluarkan dari pilihan karena bergantung pada
konteks daftar, dan kalimat pertama selalu dipertahankan.

## 6. Format sitasi APA 7

Perintah yang dijalankan:

```bash
python3 examples/sitasi/sitasi.py examples/sitasi/referensi.bib
```

Hasil: 3 entri terformat. Vaswani dkk. (2017) menjadi "Vaswani, A.,
Shazeer, N., Parmar, N., Uszkoreit, J., Jones, L., Gomez, A.N.,
Kaiser, L., dan Polosukhin, I. (2017). Attention Is All You Need.
Advances in Neural Information Processing Systems, 30." Lewis dkk.
(2020) dan OpenAI (2023) juga terformat lengkap dengan halaman
7871-7881 untuk Lewis. Satu perbaikan sempat terjadi saat
pengembangan: penulis korporat `{{OpenAI}}` di BibTeX gagal dibaca
parser karena kurung kurawal ganda, sehingga penulisnya kosong. Setelah
parser menormalkan kurung kurawal ganda, OpenAI terbaca sebagai
penulis.

## 7. Pemeriksa kesenjangan literatur

Perintah yang dijalankan:

```bash
python3 examples/telaah-literatur/periksa-kesenjangan.py examples/telaah-literatur/tabel-perbandingan.md
```

Hasil: 3 sumber dibandingkan pada 5 aspek, 1 kesenjangan ditemukan,
yaitu aspek "Data yang dipakai" untuk OpenAI (2023) yang masih berisi
tanda tanya. Skrip juga memeriksa jumlah sel tiap baris dan melaporkan
sel kosong.

## 8. Pemeriksa struktur dokumen teknis

Perintah yang dijalankan:

```bash
python3 examples/penulisan-teknis/periksa-struktur.py examples/penulisan-teknis/dokumen-contoh.md
```

Hasil: 4 bab dengan penomoran berurutan, 5 subbab diperiksa, caption
Gambar 1 dan Tabel 1 masing-masing punya rujukan di teks, dan pesan
akhir "Lolos: struktur dokumen konsisten."

## 9. Yang masih untested

| Item | Alasan |
|---|---|
| Perintah `claude mcp add` untuk Tavily dan Exa | Tidak ada kunci API di VM ini |
| GPT Researcher | Butuh kunci API model dan pencarian |
| Firecrawl | Butuh kunci API atau Docker untuk self-host |
| Docling dan Unstructured | Butuh unduhan model dan dependensi berat, belum dipasang |
| Konversi PDF dan DOCX dengan MarkItDown | Tidak ada berkas contoh PDF atau DOCX di VM ini |
| Typst, Mermaid, D2, Quarto, Sphinx, Pandoc | Tidak ada yang terpasang di VM ini |
| Zotero dan Better BibTeX | Tidak ada yang terpasang di VM ini |
| OpenAlex dan Semantic Scholar berkunci | Tidak ada kunci API di VM ini |
| Skill dokumen dari `anthropics/skills` dan `openai/skills` | Butuh agen Claude Code atau Codex untuk menjalankan perintahnya |
| Pencarian Crossref dengan query lain | Hanya satu query yang dijalankan, query lain belum dicoba |
