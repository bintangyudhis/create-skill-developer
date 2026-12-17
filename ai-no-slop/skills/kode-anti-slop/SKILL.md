---
name: kode-anti-slop
description: "Tulis dan periksa kode yang bersih dari pola generik hasil AI. Pakai saat menulis, mengedit, atau mereview kode: komentar, abstraksi, dependensi, dan penamaan. Tangkap komentar berlebihan, abstraksi yang tidak perlu, fungsi dan dependensi fiktif, dan kode yang tidak pernah dijalankan. Wajib build dan tes lolos sebelum commit."
---

# Kode Anti Slop

Kode yang bagus dibaca seperti catatan insinyur untuk orang berikutnya, bukan seperti naskah tutorial. Skill ini menangkap pola kode hasil generate yang paling mudah dikenali: komentar yang mengulang kode, abstraksi yang tidak dipakai, nama yang dikarang, dan klaim selesai tanpa tes.

Aturan pertama: jangan pernah mengarang nama fungsi, endpoint, kolom, atau opsi konfigurasi. Bila tidak ketemu di kode sumber atau dokumentasi resmi, cari lagi atau nyatakan belum tahu.

## Cara pakai

1. Baca kode di sekitar perubahan dan ikuti pola yang sudah dipakai repo itu, bukan pola dari proyek lain.
2. Periksa tanda tangan fungsi dan API dari kode sumber atau dokumentasi resmi sebelum memakainya.
3. Tulis perubahan, lalu jalankan build dan tes. Sebutkan dengan jelas bagian yang tidak teruji dan alasannya.
4. Baca ulang diff sebelum commit. Pastikan tidak ada perubahan di luar yang diminta dan tidak ada secret yang ikut.

## Pola 1: Komentar yang mengulang kode

- **Pola:** komentar yang hanya mengulang baris berikutnya: `// Initialize the variable` di atas `let count = 0`, `// User class` di atas `class User`, `// Validate user` di atas `function validateUser`, dan JSDoc yang hanya mengulang tanda tangan fungsi.
- **Alasan:** komentar itu menggandakan beban baca tanpa menambah apa pun. Kode sudah mengatakannya, komentar hanya mengulang.
- **Buruk:**
  ```js
  // Initialize the counter
  let count = 0;
  // Loop through items
  for (const item of items) {
    // Get item name
    const name = item.name;
    // Increment counter
    count++;
  }
  // Return result
  return count;
  ```
- **Baik:**
  ```js
  let count = 0;
  for (const item of items) {
    count++;
  }
  return count;
  ```

## Pola 2: Komentar dekoratif dan narasi alur

- **Pola:** banner pemisah dari karakter berulang (`// ======`), label HURUF KAPITAL, `// Step 1`, `// Step 2`, `// First`, `// Next`, `// Finally`, label kosong (`// Main logic`, `// Helper function`, `// Entry point`), dan penanda akhir (`} // end if`).
- **Alasan:** dekorasi adalah pesannya, dan narasi alur sudah terlihat dari control flow. Label kosong menamai kategori, bukan fakta.
- **Buruk:**
  ```js
  // =======================
  // MAIN LOGIC
  // =======================
  // Step 1: Validate input
  validate(input);
  // Step 2: Process request
  process(input);
  // Step 3: Return response
  return result;
  } // end if
  ```
- **Baik:**
  ```js
  validate(input);
  process(input);
  return result;
  ```

## Pola 3: Komentar yang menjelaskan alasan, bukan apa

Komentar yang layak dipertahankan menjelaskan hal yang tidak terlihat di kode: alasan, batasan, perilaku yang tidak jelas, dan jebakan.

- **Buruk:** `// This function validates the credentials` di atas fungsi bernama `validateCredentials`.
- **Baik:**
  ```js
  // Stripe may retry webhook deliveries for up to three days.
  // Ignore duplicate events using the event ID.
  ```
- **Aturan panjang:** satu baris, dua baris hanya bila baris kedua membawa fakta baru. Jangan pernah tiga baris untuk satu fakta. Nilai bukan panjang.

## Pola 4: Abstraksi yang tidak perlu

- **Pola:** factory, manager, helper, dan lapisan abstraksi untuk satu pemakaian. Fungsi yang hanya memanggil satu fungsi lain. Konfigurasi untuk nilai yang tidak pernah berubah.
- **Alasan:** abstraksi yang tidak dipakai adalah biaya baca. Setiap lapisan baru memaksa pembaca melompat untuk memahami satu alur.
- **Buruk:**
  ```js
  class UserValidationManager {
    constructor(validatorFactory) {
      this.validator = validatorFactory.createValidator();
    }
    validate(user) {
      return this.validator.validate(user);
    }
  }
  ```
- **Baik:**
  ```js
  function validateUser(user) {
    if (!user.email.includes("@")) return false;
    return user.age >= 17;
  }
  ```

## Pola 5: Fungsi dan dependensi fiktif

- **Pola:** memanggil fungsi, endpoint, atau pustaka yang tidak ada di repo dan tidak ada di dokumentasi resmi. Mengarang nama opsi konfigurasi. Menulis `import` dari paket yang belum dipasang dan tidak tercatat di manifest.
- **Alasan:** ini kegagalan paling berbahaya. Kode yang memanggil hal fiktif tidak akan jalan, dan pembaca harus membuktikan ketiadaan itu sendiri.
- **Buruk:**
  ```js
  import { superCache } from "turbo-cache-pro";
  const result = await superCache.fetchWithAI(url, { smartMode: true });
  ```
  Paket `turbo-cache-pro` tidak ada, fungsi `fetchWithAI` tidak ada, opsi `smartMode` tidak ada.
- **Baik:**
  ```js
  import { readFile } from "node:fs/promises";
  const text = await readFile(path, "utf8");
  ```
  Setiap nama di atas bisa dicek di dokumentasi Node.js resmi. Bila memakai pustaka luar, catat nama, versi, dan tautan dokumentasinya di README atau di komentar satu baris.

## Pola 6: Placeholder yang berpura-pura selesai

- **Pola:** fungsi yang mengembalikan data hardcode dan diberi nama seperti fungsi nyata, TODO kabur (`// TODO: improve this`, `// Add more validation`), dan kode mati yang dibiarkan.
- **Alasan:** TODO kabur adalah kebisingan. Ia menamai perasaan, bukan tugas. Placeholder yang terlihat selesai menipu pembaca dan tes.
- **Buruk:**
  ```js
  function getUserBalance(userId) {
    // TODO: improve this later
    return 100000;
  }
  ```
- **Baik:**
  ```js
  function getUserBalance(userId) {
    throw new Error("getUserBalance belum diimplementasi: butuh endpoint /api/balance");
  }
  ```
  Bila bagian memang ditunda, tandai dengan jelas di laporan, bukan disembunyikan di kode. TODO hanya dipertahankan bila menyebut tugas spesifik yang bisa dikerjakan.

## Pola 7: Penanganan gagal yang hilang

- **Pola:** kode yang hanya menangani jalur sukses: respons kosong, timeout, dan input tidak sah tidak ditangani. Error ditelan diam-diam dengan `catch {}` kosong.
- **Alasan:** kode yang hanya jalan di jalur ideal belum selesai. Jalur gagal adalah bagian dari fitur.
- **Buruk:**
  ```js
  async function loadUser(id) {
    const res = await fetch(`/api/users/${id}`);
    return res.json();
  }
  ```
- **Baik:**
  ```js
  async function loadUser(id) {
    const res = await fetch(`/api/users/${id}`);
    if (!res.ok) throw new Error(`gagal memuat user ${id}: HTTP ${res.status}`);
    return res.json();
  }
  ```

## Pola 8: Validasi dan keamanan di batas sistem

- **Pola:** input dari formulir, parameter URL, dan badan request dipakai langsung tanpa validasi. Secret, token, dan kunci API tertulis di kode atau di commit.
- **Alasan:** batas sistem adalah tempat input yang tidak dipercaya masuk. Secret di commit tidak bisa ditarik kembali dari riwayat git.
- **Baik:**
  ```js
  function getPage(query) {
    const page = Number.parseInt(query.page, 10);
    if (!Number.isInteger(page) || page < 1) return 1;
    return page;
  }
  ```
- **Larangan:** jangan pernah commit berkas env, kunci API, token, atau kredensial dalam bentuk apa pun. Periksa `git status` dan `git diff` sebelum commit.

## Gerbang sebelum commit

Jalankan ini sebelum commit apa pun. Semua jawaban harus ya:

- [ ] Build proyek lolos dan tes yang ada sudah dijalankan, hasilnya dilaporkan apa adanya.
- [ ] Setiap nama fungsi, endpoint, kolom, dan opsi konfigurasi dicek dari kode sumber atau dokumentasi resmi.
- [ ] Tidak ada dependensi yang tidak tercatat di manifest dan tidak ada import fiktif.
- [ ] Komentar hanya menjelaskan alasan, batasan, atau perilaku yang tidak jelas. Tidak ada komentar yang mengulang kode, banner dekoratif, narasi langkah, label kosong, atau TODO kabur.
- [ ] Jalur gagal ditangani secara eksplisit dan input divalidasi di batas sistem.
- [ ] Kode mati dan import yang tidak terpakai sudah dihapus.
- [ ] Diff dibaca ulang dan tidak ada perubahan di luar yang diminta.
- [ ] Tidak ada secret, token, atau kredensial di diff.
- [ ] Bagian yang tidak teruji disebutkan dengan jelas beserta alasannya.
