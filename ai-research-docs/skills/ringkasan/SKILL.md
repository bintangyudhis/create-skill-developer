---
name: ringkasan
description: "Meringkas dokumen panjang tanpa mengubah makna, dari draf mesin sampai ringkasan akhir yang diperiksa manusia. Pakai saat pengguna minta ringkasan artikel, laporan, atau bab buku, atau saat pengguna minta memeriksa apakah sebuah ringkasan masih setia pada sumbernya."
---

# Ringkasan

Sumber: `microsoft/markitdown` (MIT, commit `06dd724d5ea9`), `DS4SD/docling` (MIT, commit `8020a63ab69d`), `Unstructured-IO/unstructured` (Apache-2.0, commit `375c32e34583`). Detail skor ada di `CURATION.md`.

## 1. Ubah dokumen menjadi teks bersih dulu

Ringkasan yang baik mulai dari teks yang bersih. PDF, DOCX, dan HTML
diubah menjadi Markdown dulu sebelum diringkas. MarkItDown dari
Microsoft melakukan ini untuk banyak format, dan Docling dari IBM
menangani PDF yang rumit dengan tabel. Unstructured mengubah dokumen
menjadi data terstruktur bila ringkasan butuh memisahkan judul, tabel,
dan isi.

MarkItDown teruji jalan di VM ini. Contoh pada dokumen contoh repo ini:

```bash
~/.venvs/research-test/bin/python -c "
from markitdown import MarkItDown
r = MarkItDown().convert('examples/ringkasan/dokumen-contoh.md')
print(len(r.text_content))"
```

Hasil yang benar: 3172 karakter, isi lengkap termasuk judul. Angka
lengkap ada di `TESTED.md`. Docling dan Unstructured masih untested di
VM ini karena butuh unduhan model dan dependensi berat.

## 2. Baca seluruh dokumen sebelum memilih

Ringkasan yang hanya membaca paragraf awal akan kehilangan kesimpulan
yang biasanya ada di akhir. Baca seluruh dokumen, lalu tulis daftar
gagasan utama dalam kalimatmu sendiri. Daftar ini menjadi kerangka
ringkasan. Bila satu gagasan tidak bisa ditulis dalam satu kalimat,
gagasan itu belum dipahami dengan cukup.

## 3. Pilih pendekatan yang sesuai dengan risiko

Ada dua pendekatan. Ekstraktif memilih kalimat asli dari dokumen.
Abstraktif menulis ulang isi dengan kalimat baru. Pilih ekstraktif
bila ketepatan lebih penting daripada keluwesan, misalnya dokumen
teknis dan laporan. Pilih abstraktif bila ringkasan harus dibaca
lancar oleh orang awam, dan periksa tiap klaimnya sesudah itu karena
model bisa menambah fakta yang salah.

Contoh nyata dari repo ini, `examples/ringkasan/ringkas.py`, adalah
perangkum ekstraktif berbasis frekuensi kata kunci:

```bash
python3 examples/ringkasan/ringkas.py examples/ringkasan/dokumen-contoh.md 3
```

Hasil yang benar: 33 kalimat asli menjadi 3 kalimat. Angka lengkap ada
di `TESTED.md`. Salah satu kalimat draf mesin, yaitu "Kalimat seperti
itu membingungkan pembaca ringkasan", dibuang di ringkasan akhir karena
kata "seperti itu" kehilangan rujukannya di luar paragraf aslinya. Itu
contoh nyata batasan pendekatan ekstraktif, dan alasan draf mesin tidak
boleh langsung dipakai.

## 4. Tulis ringkasan akhir dengan tiga pemeriksaan

Ringkasan akhir diperiksa dengan tiga pertanyaan sebelum dipakai:

1. Cakupan: apakah semua gagasan utama dari daftar langkah 2 ada di
   ringkasan.
2. Kesetiaan: apakah tiap kalimat ringkasan bisa dilacak ke kalimat
   atau tabel di dokumen asli. Bila tidak bisa, kalimat itu dibuang.
3. Keringkasan: apakah ringkasan cukup pendek. Patokan umum adalah
   10 sampai 20 persen dari panjang dokumen asli untuk dokumen panjang,
   dan satu paragraf untuk artikel pendek.

Contoh ringkasan akhir yang lolos tiga pemeriksaan ada di
`examples/ringkasan/ringkasan.md`. Ringkasan itu ditulis manusia dari
8 paragraf dokumen contoh dan menyebut sumber alatnya dengan nama.

## 5. Salin angka dan istilah teknis persis

Angka, nama versi, tanggal, dan istilah teknis disalin persis dari
dokumen asli tanpa pembulatan dan tanpa sinonim. "11 persen" tidak
boleh menjadi "sekitar sepersepuluh", dan "Transformer" tidak boleh
menjadi "model AI". Bila dokumen asli memakai tabel, ringkasan menyebut
angka kunci dari tabel itu atau menautkan tabelnya, bukan
mengabaikannya.

## 6. Sebutkan cara ringkasan dibuat

Ringkasan yang dipakai orang lain harus menyebut caranya dibuat, yaitu
apakah ditulis manusia, draf mesin yang diperiksa manusia, atau murni
mesin. Ringkasan murni mesin tidak boleh dikutip sebagai sumber.
Ringkasan di `examples/ringkasan/ringkasan.md` menyebut caranya dibuat
di catatan akhirnya.
