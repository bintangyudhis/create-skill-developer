# 1. Pendahuluan

Dokumen ini adalah contoh dokumen teknis yang strukturnya bisa diperiksa
oleh `periksa-struktur.py`. Dokumen ini menjelaskan cara kerja
perangkum ekstraktif di `examples/ringkasan/ringkas.py`.

## 1.1 Latar Belakang

Ringkasan otomatis dibutuhkan karena dokumen panjang memakan waktu baca
yang besar. Perangkum ekstraktif dipilih karena hasilnya selalu berupa
kalimat asli dari dokumen, sehingga risiko menambah fakta yang salah
lebih kecil dibanding pendekatan abstraktif.

## 1.2 Tujuan

Tujuan dokumen ini adalah menjelaskan cara kerja perangkum, batasannya,
dan cara mengujinya. Pembaca yang dituju adalah mahasiswa yang baru
pertama kali menulis dokumen teknis.

# 2. Cara Kerja

Perangkum bekerja dalam tiga langkah, lihat Gambar 1 dan Tabel 1.

## 2.1 Pecah Kalimat

Teks dipecah menjadi kalimat dengan pemisah titik, tanda seru, dan tanda
tanya. Kalimat yang lebih pendek dari 20 karakter dibuang karena biasanya
berupa judul atau label.

## 2.2 Beri Skor

Tiap kalimat diberi skor dari frekuensi kata kuncinya. Kata yang muncul
sering di seluruh dokumen menaikkan skor kalimat yang memuatnya. Kata
henti seperti "yang" dan "dan" diabaikan supaya tidak mendominasi skor.

## 2.3 Pilih Kalimat

Tiga kalimat dengan skor tertinggi dipilih, ditambah kalimat pertama
dokumen. Hasilnya diurutkan kembali mengikuti urutan aslinya supaya
ringkasan tetap enak dibaca.

Gambar 1. Alur tiga langkah perangkum ekstraktif.

Tabel 1. Perbandingan pendekatan ringkasan.

| Pendekatan | Risiko tambah fakta | Butuh model besar |
|---|---|---|
| Ekstraktif | Rendah | Tidak |
| Abstraktif | Tinggi | Ya |

# 3. Batasan

Perangkum ini tidak memahami makna kalimat. Kalimat dengan kata kunci
yang sama bisa terpilih dua kali walau isinya hampir sama. Perangkum ini
juga tidak memeriksa apakah kalimat yang dipilih masih masuk akal tanpa
konteks paragrafnya. Pemeriksaan akhir tetap menjadi tugas manusia,
lihat Bab 1.

# 4. Pengujian

Pengujian dilakukan dengan menjalankan `ringkas.py` pada dokumen contoh
dan memeriksa jumlah kalimat hasil serta isinya. Hasil pengujian
tercatat di `TESTED.md` di akar repo ini.
