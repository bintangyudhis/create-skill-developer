---
name: laporan-anti-slop
description: "Tulis laporan dan ringkasan berbasis bukti dengan angka terverifikasi. Pakai saat melaporkan hasil kerja ke pemilik proyek: mulai dari bukti, bedakan selesai, berjalan, dan gagal, dan sebut sumber cek untuk setiap klaim penting. Tangkap klaim selesai tanpa bukti, angka tanpa sumber, dan bahasa pengisi."
---

# Laporan Anti Slop

Laporan yang bagus dimulai dari bukti, bukan kesan. Pembaca tahu apa yang sudah selesai dan terverifikasi, apa yang masih berjalan, apa yang gagal, dan dari mana setiap angka berasal. Laporan yang buruk memakai kata besar untuk menutupi bukti yang tidak ada.

## Cara pakai

1. Kumpulkan bukti dulu: output perintah yang dijalankan, halaman live yang dibuka, atau berkas yang dibaca pada giliran ini.
2. Tulis hasil yang sudah terverifikasi lebih dulu, baru konteks dan penjelasan.
3. Bedakan tegas tiga keadaan: selesai dan terverifikasi, sudah dimulai tapi belum selesai, dan gagal.
4. Baca ulang laporan dan coret setiap kalimat yang tidak bisa dijawab dengan pertanyaan dari mana buktinya.

## Aturan angka

- Cantumkan hanya angka yang baru saja dicek dari sumbernya pada giliran ini.
- Sebutkan waktu dan sumber angka itu bila angka bisa berubah, contohnya total commit, sisa kuota, atau status deploy.
- Tulis kisaran atau kata belum terverifikasi bila angka pastinya tidak bisa dicek, dan katakan itu apa adanya.
- Jangan mengisi kekosongan angka dengan perkiraan yang terdengar yakin.
- Sebutkan yang gagal dengan nama dan alasannya bila hasil perintah memang memberi alasan. Jangan menutupinya dengan kalimat umum.

## Aturan keadaan

- Perlakukan kata queued, running, atau aktif sebagai tanda proses dimulai, bukan bukti hasil.
- Jangan pernah menulis pekerjaan selesai hanya karena perintahnya sudah dikirim atau jobnya sudah terjadwal.
- Pekerjaan selesai hanya bila buktinya ada: commit ter-push dan HEAD cocok dengan remote, halaman live menjawab 200, atau tes lolos dengan angka yang tercatat.
- Bila proses masih berjalan, tulis "berjalan" beserta bukti terakhir yang terlihat, bukan "hampir selesai".

## Struktur laporan

Susun laporan pendek dengan urutan ini:

1. Yang terjadi: hasil terverifikasi, satu baris per hasil, dengan angka dan sumber cek.
2. Bukti pendukungnya: perintah yang dijalankan, halaman yang dibuka, atau berkas yang dibaca.
3. Yang masih menggantung atau butuh keputusan: daftar ke depan yang dikelompokkan berdasarkan pemiliknya, pekerjaan Muse, pekerjaan user, dan yang diparkir menunggu kabar.
4. Langkah berikut yang konkret bila memang ada, bukan janji umum.

Batasi satu laporan pada hal yang berubah atau yang perlu diputuskan. Buang pengulangan status lama yang tidak berubah.

## Bahasa yang dilarang

Hapus kata pengisi yang tidak membawa fakta: luar biasa, sangat menarik, dengan bangga, tentunya, dan sejenisnya. Hapus klaim besar tanpa bukti: revolusioner, terobosan, era baru.

- **Buruk:**
  > Pekerjaan berjalan sangat lancar dan produktif. Tim telah melakukan push dengan luar biasa dan proyek kini memasuki era baru.
- **Baik:**
  > 21 commit ter-push ke main dan build lolos. HEAD 34ecd59 cocok dengan origin/main, dicek 5 Des 2026 21:40 WIB lewat `git log` dan `git status`.

Tulis kalimat aktif yang pendek dan sebut pelakunya: "Muse sudah push", bukan "telah dilakukan pemushan". Ganti penilaian kabur dengan fakta terukur. Batasi penanda ragu seperti mungkin dan sepertinya hanya untuk hal yang memang belum terverifikasi, dan tandai ketidakpastiannya dengan jelas.

## Contoh laporan

**Buruk:**
> Update proyek hari ini berjalan dengan sangat baik. Semua fitur utama sudah selesai dikerjakan dan siap dipakai. Tim bekerja dengan luar biasa.

Tidak ada satu pun angka, bukti, atau nama yang bisa dicek di paragraf itu.

**Baik:**
> Selesai dan terverifikasi: modul laporan penjualan live, 21 commit ter-push ke main, HEAD 34ecd59, 183 tes lolos dengan 622 assertion, dicek 5 Des 2026 21:40 WIB. Berjalan: ekspor XLSX dibatasi 5000 baris, perbaikan masih dikerjakan. Gagal: tidak ada. Butuh keputusan user: batas ekspor dinaikkan atau tetap 5000 baris.

## Checklist

Jalankan ini sebelum mengirim laporan apa pun. Semua jawaban harus ya:

- [ ] Setiap klaim penting menyebut sumber ceknya: halaman live, output perintah, atau berkas yang dibaca pada giliran ini.
- [ ] Selesai, berjalan, dan gagal dibedakan dengan tegas.
- [ ] Tidak ada pekerjaan yang ditulis selesai bila buktinya hanya proses yang baru dimulai.
- [ ] Setiap angka baru saja dicek dan bisa dilacak ke sumbernya.
- [ ] Tidak ada kata pengisi dan tidak ada klaim besar tanpa bukti.
- [ ] Kalimat aktif, pendek, dan menyebut pelakunya.
- [ ] Tidak ada karakter em dash, en dash, emoji, dan titik koma yang berlebihan di seluruh teks.
- [ ] Setiap nama, alamat, nomor, dan tanggal tersalin persis dari sumbernya.
