---
name: motion-ui
description: Pakai skill ini saat menambahkan animasi ke antarmuka web, atau saat animasi yang ada terasa lambat, patah, atau mengganggu. Mencakup animasi UI dasar, transisi, dan motion graphics sederhana dengan contoh nyata.
---

# Motion UI

Animasi yang baik tidak terlihat sebagai animasi. Ia memberi tahu pengguna apa yang berubah dan ke mana perginya. Bila pengguna memperhatikan animasinya, bukan isinya, animasi itu berlebihan.

## Langkah kerja

### 1. Pilih apa yang dianimasikan

Animasikan hanya empat hal ini:

- Kemunculan: elemen masuk dengan fade dan geser pendek, 150 sampai 300 milidetik.
- Perubahan status: tombol berubah warna, ikon berputar saat memuat.
- Perpindahan: kartu berpindah tempat saat daftar diurutkan ulang.
- Umpan balik: tombol mengecil sedikit saat ditekan.

Jangan menganimasikan teks panjang, latar belakang halaman, atau elemen yang tidak berubah.

### 2. Contoh input ke output

Kebutuhan: kartu notifikasi muncul dari atas saat ada pesan baru.

Contoh CSS murni, tanpa dependensi, ada di `examples/motion-contoh/demo.html`. Buka di browser dan klik tombolnya. Kartu masuk dengan fade dan geser 12 piksel ke bawah selama 250 milidetik, lalu berhenti. Tidak ada gerakan lanjutan.

```css
.card {
  opacity: 0;
  transform: translateY(-12px);
  transition: opacity 250ms ease-out, transform 250ms ease-out;
}

.card.tampil {
  opacity: 1;
  transform: translateY(0);
}
```

### 3. Aturan durasi dan easing

- Durasi: 150 sampai 300 milidetik untuk UI. Di atas 500 milidetik terasa lambat.
- Easing: `ease-out` untuk elemen masuk, `ease-in` untuk elemen keluar, `ease-in-out` untuk elemen berpindah.
- Jangan memakai animasi berulang tanpa henti, kecuali indikator memuat.

### 4. Animasi JavaScript dengan Motion dan anime.js

Untuk animasi yang tidak bisa dibuat dengan CSS saja, pakai Motion (motiondivision/motion, MIT) atau anime.js (juliangarnier/anime, MIT). Contoh Motion:

```js
import { animate } from "motion"

animate(".card", { opacity: [0, 1], y: [-12, 0] }, { duration: 0.25 })
```

Contoh anime.js:

```js
anime({
  targets: ".card",
  opacity: [0, 1],
  translateY: [-12, 0],
  duration: 250,
  easing: "easeOutQuad"
})
```

Kedua contoh di atas belum diuji jalan di VM ini, lihat TESTED.md. Demo CSS di `examples/motion-contoh/demo.html` sudah teruji sebagai berkas.

### 5. Hormati preferensi pengguna

Tambahkan aturan ini di CSS, supaya animasi mati untuk pengguna yang memintanya:

```css
@media (prefers-reduced-motion: reduce) {
  * {
    animation-duration: 0.01ms;
    transition-duration: 0.01ms;
  }
}
```

### 6. Periksa performa

Animasikan hanya `opacity` dan `transform`. Keduanya tidak memaksa browser menghitung ulang tata letak. Jangan menganimasikan `width`, `height`, `top`, atau `left`, karena tiap frame memaksa hitung ulang dan animasi jadi patah di perangkat lemah.

## Larangan

- Jangan memakai animasi untuk menyembunyikan loading yang lama. Perbaiki loadingnya, jangan menutupinya.
- Jangan memakai animasi masuk yang panjang di setiap halaman. Pengguna yang kembali tidak mau menunggu.
- Jangan memakai efek yang berkedip cepat. Efek itu berbahaya bagi pengguna dengan epilepsi fotosensitif.
