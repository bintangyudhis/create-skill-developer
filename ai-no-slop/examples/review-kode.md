# Contoh Review: Kode

Kode yang direview: potongan JavaScript di bawah ini, ditulis khusus sebagai bahan review di repo ini. Potongan ini meniru kode hasil generate yang umum: komentar berlebihan, abstraksi yang tidak perlu, fungsi fiktif, dan jalur gagal yang hilang. Review dilakukan dengan `templates/review-checklist.md` bagian D dan skill `kode-anti-slop`.

## Kode yang direview

```js
// =======================
// USER MANAGER
// =======================
import { superCache } from "turbo-cache-pro";

class UserDataManager {
  constructor(validatorFactory) {
    // Initialize the validator
    this.validator = validatorFactory.createValidator();
  }

  // Step 1: Validate user
  // Step 2: Fetch data
  // Step 3: Return result
  async getUserData(userId) {
    // Validate user
    this.validator.validate(userId);
    // Fetch from cache with AI
    const data = await superCache.fetchWithAI(`/users/${userId}`, { smartMode: true });
    // Return result
    return data;
  }
}

// Helper function
function calculateTotal(items) {
  // Initialize the total
  let total = 0;
  // Loop through items
  for (const item of items) {
    // Get item price
    const price = item.price;
    // Add to total
    total += price;
  }
  // Return total
  return total;
} // end calculateTotal
```

## Temuan

| No | Lokasi | Temuan | Perbaikan |
|---|---|---|---|
| 1 | Baris 1 sampai 3 | Banner dekoratif `// ======` dan label `USER MANAGER` huruf kapital | Hapus banner, atau ganti dengan satu baris biasa bila label memang dibutuhkan |
| 2 | Baris 4 | Import fiktif: paket `turbo-cache-pro` tidak ada dan tidak tercatat di manifest | Hapus, ganti dengan cara ambil data yang nyata dan tercatat |
| 3 | Baris 6 sampai 10 | Kelas `UserDataManager` dengan factory hanya untuk memanggil satu validator | Ganti dengan fungsi biasa yang memanggil validator secara langsung |
| 4 | Baris 8 | Komentar mengulang kode: `// Initialize the validator` | Hapus |
| 5 | Baris 12 sampai 14 | Narasi langkah `// Step 1`, `// Step 2`, `// Step 3` | Hapus, alur sudah terlihat dari kode |
| 6 | Baris 16 sampai 20 | Komentar mengulang tiap baris: `// Validate user`, `// Fetch from cache with AI`, `// Return result` | Hapus semuanya |
| 7 | Baris 19 | Fungsi fiktif `fetchWithAI` dan opsi fiktif `smartMode` | Hapus, pakai `fetch` biasa dengan penanganan error |
| 8 | Baris 19 | Jalur gagal hilang: tidak ada cek `res.ok`, tidak ada penanganan respons kosong | Tambah cek status dan lempar error yang jelas |
| 9 | Baris 23 | Label kosong `// Helper function` | Hapus |
| 10 | Baris 25 sampai 35 | Komentar di tiap baris trivial: `// Initialize the total`, `// Loop through items`, `// Get item price`, `// Add to total`, `// Return total` | Hapus semuanya, biarkan kode berdiri sendiri |
| 11 | Baris 36 | Penanda akhir `} // end calculateTotal` | Hapus |

## Versi yang sudah diperbaiki

```js
async function getUserData(userId) {
  const res = await fetch(`/users/${userId}`);
  if (!res.ok) throw new Error(`gagal memuat user ${userId}: HTTP ${res.status}`);
  return res.json();
}

function calculateTotal(items) {
  let total = 0;
  for (const item of items) {
    total += item.price;
  }
  return total;
}
```

Versi ini lebih pendek, tidak memanggil hal fiktif, dan menangani jalur gagal. Komentar tidak dibutuhkan karena tidak ada alasan, batasan, atau perilaku tidak jelas yang perlu dijelaskan.

## Hasil

- Jumlah temuan: 11.
- Lolos: tidak. Kode ini gagal di 6 dari 9 baris checklist bagian D.
- Temuan paling berbahaya: nomor 2 dan 7, fungsi dan paket fiktif. Kode yang memanggil hal yang tidak ada tidak akan jalan.
- Catatan: versi yang diperbaiki di atas belum dijalankan di proyek nyata. Label: `untested` sebagai potongan mandiri. Pola perbaikannya memakai `fetch` dan `res.ok` dari API web standar yang terdokumentasi.
