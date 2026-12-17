---
name: strategi-testing
description: "Merancang strategi testing: piramida tes, coverage yang jujur, tes yang rapuh dan cara memperbaikinya, serta kapan memakai mutation testing. Pakai saat pengguna minta rencana testing proyek, penjelasan piramida tes, arti angka coverage, atau perbaikan tes yang sering gagal sendiri."
---

# Strategi Testing

Sumber: `coveragepy/coveragepy` (Apache-2.0, commit `4dec1c06b91a`), `pytest-dev/pytest-cov` (MIT), `boxed/mutmut` (BSD-3-Clause, commit `7b16732c005e`), `pytest-dev/pytest` (MIT, commit `31c93e405dc6`). Detail skor ada di `CURATION.md`.

## 1. Piramida tes: banyak di bawah, sedikit di atas

Piramida tes punya tiga lapis. Unit test di bawah: banyak, cepat, murah, dan mengetes satu fungsi. Integration test di tengah: lebih sedikit, mengetes gabungan modul dan database. E2E test di atas: paling sedikit, lambat, dan hanya mengetes alur pengguna yang paling penting. Bila piramida terbalik, yaitu e2e paling banyak, tiap perubahan kecil memecahkan banyak tes lambat dan tim berhenti menjalankan tes.

Aturan praktis: alur yang hanya bisa dibuktikan lewat browser ditulis sebagai e2e, sisanya turun ke lapis yang lebih bawah. Logika diskon tidak butuh browser, jadi unit test cukup. Login butuh browser, jadi satu atau dua e2e sudah cukup.

## 2. Coverage yang jujur

Coverage mengukur baris kode yang dijalankan tes, bukan kebenaran tes. Angka 100 persen pada modul kecil bisa berarti baik, bisa juga berarti tes hanya menjalankan baris tanpa memeriksa hasil. Contoh nyata dari repo ini: `kalkulator.py` mencapai 100 persen dengan perintah berikut, dan angkanya jujur karena tiap tes memeriksa hasil dan error, bukan hanya memanggil fungsi.

```bash
python3 -m pytest -q --cov=kalkulator --cov-report=term examples/unit-python/test_kalkulator.py
```

Hasil yang benar:

```text
Name            Stmts   Miss  Cover
-----------------------------------
kalkulator.py      24      0   100%
-----------------------------------
TOTAL              24      0   100%
```

Tiga kesalahan umum soal coverage:

- Menjadikan angka coverage sebagai target, sehingga tes ditulis untuk menaikkan angka, bukan untuk membuktikan perilaku.
- Menilai proyek dari satu angka total, padahal modul penting bisa 40 persen dan modul sepele 100 persen.
- Menghapus tes yang sulit demi angka, atau menulis tes tanpa assertion demi baris yang tereksekusi.

Coverage yang sehat dipakai sebagai peta: lihat baris yang tidak tertutup, tanyakan apakah baris itu perilaku yang penting, lalu tulis tes untuk perilaku itu bila jawabannya ya.

## 3. Tes yang rapuh dan cara memperbaikinya

Tes rapuh adalah tes yang gagal padahal perilaku tidak berubah, atau gagal hanya kadang-kadang. Penyebab dan perbaikannya:

| Penyebab | Perbaikan |
|---|---|
| Menunggu dengan `sleep` angka tetap | Tunggu kondisi yang terlihat, seperti elemen muncul atau respons datang |
| Selektor memakai class hasil generate atau posisi DOM | Pakai `data-testid`, role, atau label, lihat skill e2e-test |
| Bergantung pada urutan jalan atau data sisa tes lain | Tiap tes menyiapkan datanya sendiri dan membersihkannya |
| Bergantung pada jam, tanggal, atau angka acak | Bekukan jam atau beri seed pada generator acak |
| Memakai jaringan atau layanan luar sungguhan | Mock pada batas luar, lihat skill unit-test |
| Data bersama yang diubah tes lain | Pakai database atau state baru per tes |

Bila tes gagal kadang-kadang, jangan langsung diperbaiki dengan menambah `sleep`. Jalankan tes itu berulang sampai gagalnya bisa diulang, baru cari penyebabnya.

## 4. Mutation testing: memeriksa apakah tes benar-benar menguji

Mutation testing mengubah kode sedikit, contohnya mengganti `+` jadi `-` atau `>` jadi `>=`, lalu menjalankan tes. Bila tes tetap lolos, tes itu tidak membuktikan apa pun pada baris tersebut dan mutan itu disebut selamat. Mutmut adalah tool mutation testing untuk Python yang dikurasi di repo ini. Contoh pemakaian:

```bash
mutmut run --paths-to-mutate=kalkulator.py
mutmut results
```

Mutmut belum dijalankan di repo ini, lihat `TESTED.md`. Mutation testing lambat, jadi jalankan pada modul yang paling penting saja, bukan seluruh proyek sekaligus.

## 5. Kapan tes ditulis

Tulis tes bersamaan dengan kode, bukan setelah semua selesai. Tes yang ditulis belakangan cenderung hanya mengulang perilaku yang sudah ada tanpa menemukan kekurangan. Untuk bug, urutannya dibalik: tulis tes yang gagal dan mereproduksi bug dulu, lalu perbaiki kode sampai tes itu lolos. Tes itu lalu menjaga bug yang sama tidak kembali.

## 6. Strategi minimal untuk proyek baru

1. Unit test untuk tiap fungsi yang punya logika: hitung, validasi, dan percabangan.
2. API test untuk tiap endpoint: status, skema, auth, dan edge case.
3. E2E test untuk dua atau tiga alur utama saja: login, alur beli, dan alur bayar.
4. Coverage dipakai sebagai peta, bukan target, dan dilaporkan per modul.
5. Pipeline CI menjalankan semua tes pada tiap push, dan push yang gagal tes tidak boleh digabung.
