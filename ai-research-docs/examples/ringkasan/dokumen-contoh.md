# Dokumen Contoh: Ringkasan Otomatis untuk Dokumen Panjang

Dokumen ini adalah bahan latihan skill ringkasan. Dokumen ini sengaja
dibuat sepanjang delapan paragraf supaya ada bahan yang cukup untuk
diringkas. Topiknya adalah ringkasan otomatis, jadi dokumen ini membahas
dirinya sendiri.

Ringkasan otomatis adalah proses memendekkan teks panjang menjadi versi
yang lebih singkat tanpa mengubah makna intinya. Ada dua pendekatan
utama. Pendekatan ekstraktif memilih kalimat penting dari teks asli dan
menyusunnya kembali. Pendekatan abstraktif menulis ulang isi teks dengan
kalimat baru. Pendekatan ekstraktif lebih aman karena tidak menambah kata
yang tidak ada di sumber, sedangkan pendekatan abstraktif lebih luwes
tetapi berisiko menambah fakta yang salah.

Kualitas ringkasan diukur dari tiga hal. Pertama, cakupan, yaitu apakah
semua gagasan utama dari teks asli masih ada di ringkasan. Kedua,
kesetiaan, yaitu apakah ringkasan tidak menambah klaim yang tidak ada di
teks asli. Ketiga, keringkasan, yaitu apakah ringkasan cukup pendek
dibanding teks asli. Ringkasan yang baik menjaga ketiganya sekaligus dan
tidak mengorbankan satu demi yang lain.

Salah satu kesalahan umum adalah meringkas hanya dari paragraf awal.
Banyak dokumen menyimpan kesimpulan di bagian akhir, jadi ringkasan yang
hanya membaca awal akan kehilangan kesimpulan itu. Kesalahan lain adalah
menyalin kalimat yang mengandung kata ganti tanpa konteksnya, misalnya
kalimat "Hal ini terbukti efektif" tanpa menjelaskan apa yang dimaksud
dengan hal ini. Kalimat seperti itu membingungkan pembaca ringkasan.

Untuk dokumen teknis, ada aturan tambahan. Angka, nama versi, dan tanggal
harus disalin persis tanpa pembulatan dan tanpa perubahan. Istilah teknis
harus dipertahankan, bukan diganti dengan sinonim yang maknanya bergeser.
Bila dokumen asli memakai tabel, ringkasan harus menyebut angka kunci
dari tabel itu atau menautkan tabelnya, bukan mengabaikannya.

Alat bantu ringkasan bermacam macam. Ada alat berbasis aturan yang
menghitung skor kalimat dari frekuensi kata kunci, seperti contoh
`ringkas.py` di folder ini. Ada alat berbasis model bahasa yang menulis
ulang teks secara abstraktif. Ada juga alat yang mengubah dokumen PDF,
DOCX, dan HTML menjadi Markdown dulu sebelum diringkas, misalnya
MarkItDown dari Microsoft dan Docling dari IBM. Konversi ke Markdown
penting karena banyak model dan skrip bekerja paling baik pada teks
terstruktur.

Penilaian akhir ringkasan selalu butuh manusia. Mesin bisa memberi skor
otomatis, tetapi hanya pembaca yang tahu apakah ringkasan itu masih
berguna untuk keputusannya. Karena itu alur kerja yang disarankan adalah
mesin membuat draf ringkasan, lalu manusia memeriksa tiap klaim di draf
itu terhadap teks asli sebelum ringkasan dipakai. Draf yang tidak
diperiksa tidak boleh dikutip sebagai sumber.

Kesimpulan dokumen ini sederhana. Ringkasan yang baik lahir dari tiga
langkah: baca seluruh dokumen, pilih gagasan utama dengan bukti yang
jelas, dan tulis ulang secara singkat tanpa menambah klaim baru. Alat
membantu langkah pertama dan ketiga, tetapi langkah kedua, yaitu menilai
gagasan mana yang utama, tetap menjadi tanggung jawab manusia.
