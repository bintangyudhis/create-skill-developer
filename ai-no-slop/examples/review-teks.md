# Contoh Review: Teks

Teks yang direview: `examples/contoh-buruk.txt` di repo ini. Review dilakukan dengan `templates/review-checklist.md` bagian A dan B, plus skrip `examples/scripts/check-tulisan.py`. Tanggal review: 13 Des 2026.

## Hasil skrip

Perintah yang dijalankan:

```bash
python3 examples/scripts/check-tulisan.py examples/contoh-buruk.txt
```

Hasil: 10 temuan, keluar dengan kode 1. Rinciannya ada di `TESTED.md`.

## Temuan manual

Skrip menangkap pola kata, bukan semua pola. Review manual menambah 4 temuan yang tidak ditangkap skrip.

| No | Lokasi | Temuan | Perbaikan |
|---|---|---|---|
| 1 | Baris 3 | Pembuka klise ganda: "Mari kita bahas" dan "Pada artikel ini kita akan menjelajahi" | Potong keduanya, langsung ke isi |
| 2 | Baris 3 | Kata hiasan: "seamless", "luar biasa", "revolusioner" | Ganti dengan fakta: apa yang dilakukan platform, berapa angkanya |
| 3 | Baris 5 | Klaim tanpa bukti: "momen penting", "dipercaya ribuan tim di seluruh dunia" | Potong, atau ganti dengan nama dan angka nyata |
| 4 | Baris 5 | Atribusi kabur: "Para ahli berkata" tanpa nama | Potong kalimatnya, atau sebut studi dan angkanya yang nyata |
| 5 | Baris 7 sampai 10 | Daftar yang tidak perlu: tiga bullet yang isinya satu kalimat biasa | Gabung jadi satu kalimat dengan angka nyata |
| 6 | Baris 12 | Kalimat pasif tanpa pelaku: "Keputusan telah diambil" | Tulis pelakunya: "Tim produk menghentikan tier gratis karena ..." |
| 7 | Baris 12 | Pembuka sok jujur: "Sejujurnya", "pada intinya yang benar-benar penting adalah" | Potong, langsung ke isinya |
| 8 | Baris 14 | Penutup pengisi: "Kesimpulannya, produk ini menawarkan banyak manfaat" | Ganti dengan langkah berikut yang konkret |
| 9 | Baris 14 | Penutup artefak chat: "Semoga membantu! Beri tahu saya bila kamu mau penjelasan yang lebih dalam" | Potong seluruhnya |

## Hasil

- Jumlah temuan: 9 kelompok temuan (10 temuan skrip, 4 temuan manual tambahan, 5 tumpang tindih).
- Lolos: tidak. Teks ini gagal di hampir semua baris checklist bagian A.
- Versi yang sudah diperbaiki: `examples/contoh-baik.txt`. Skrip melaporkan 0 temuan pada versi itu, keluar dengan kode 0.
- Pelajaran: skrip menangkap kata, review manual menangkap struktur. Keduanya harus jalan.
