---
name: secure-code-review
description: Review kode untuk menemukan celah keamanan umum sebelum rilis. Pakai saat memeriksa route, endpoint API, query database, auth, upload file, atau outbound fetch di proyek yang kamu miliki. Beri daftar temuan dengan bukti baris kode, dampak, dan perbaikan terkecil.
---

# Secure Code Review

Cari celah yang melanggar batas kepercayaan nyata, lalu beri bukti sumber, dampak, dan perbaikan terkecil. Bukan daftar best practice tanpa bukti.

Diadaptasi dari skill lokal Yudhis `security-sweep` dan `security-audit`, ditulis ulang dengan ringkas. Atribusi: dikurasi Yudhis (bintangyudhis).

## Kapan dipakai

- Hari terakhir proyek sebelum deploy final, review penuh.
- Saat fitur baru menambah endpoint, auth, atau upload file, review ringan pada permukaan baru saja.
- Saat ada laporan kerentanan, verifikasi dulu dari sumber sebelum menyebutnya temuan.

## Langkah

### 1. Petakan permukaan

Baca route dan endpoint, lalu catat: input dari pengguna, data yang dibaca dan ditulis, siapa yang boleh mengakses, dan ke mana data mengalir keluar. Tanpa peta ini, review jadi tebak-tebakan.

### 2. Periksa tujuh kelas celah ini

1. **Secret dan kebersihan repo.** Cari token, kunci API, dan kata sandi di kode dan riwayat git. `.env` tidak boleh terlacak. Tidak ada secret di variabel `NEXT_PUBLIC_*`.
2. **Auth.** Setiap halaman dan API terlindungi mengembalikan 401 atau redirect login saat dipanggil tanpa login. Buktikan dengan `curl`, bukan dengan membaca kode. Kata sandi di-hash bcrypt atau argon2. Token punya masa berlaku dan logout benar-benar membatalkan sesi.
3. **Otorisasi dan IDOR.** Dengan dua akun uji, token akun A tidak boleh membaca, mengubah, atau menghapus data akun B. Tukar ID di URL dan API, pastikan hasilnya 403 atau 404. Cek kepemilikan jalan di server pada tiap endpoint, bukan hanya menyembunyikan tombol di UI.
4. **Input dan data.** Semua input divalidasi di server: panjang, tipe, enum, dan rentang. Validasi client saja tidak dihitung. Akses database hanya lewat parameter atau ORM, tanpa query yang dirangkai dari string. Tidak ada `dangerouslySetInnerHTML` dengan konten pengguna. Upload file punya whitelist ekstensi dan content type, batas ukuran, disimpan di luar path yang bisa dieksekusi, dan disajikan dengan content type aman. Respons error generik, tanpa stack trace atau error SQL.
5. **SSRF dan penyalahgunaan.** Fetch keluar yang dipicu input pengguna hanya ke host yang di-allowlist. Blokir IP privat dan loopback serta skema selain http dan https. Endpoint tulis publik punya rate limit dan batas ukuran body.
6. **Sesi dan cookie.** Cookie sesi memakai flag `HttpOnly`, `Secure`, dan `SameSite`. Secret sesi dari env, bukan dari kode.
7. **Header dan kebocoran info.** Respons tidak membocorkan versi server atau framework. Header keamanan dipasang, lihat skill `hardening`.

### 3. Tulis temuan dengan format tetap

Tiap temuan berisi: lokasi file dan baris, input pemicu, batas yang dilanggar, dampak nyata, dan perbaikan terkecil. Tanpa satu pun unsur ini, temuan belum siap dilaporkan.

## Contoh input ke output

Input: file `routes/login.py` berisi query login yang dirangkai dari string.

```python
query = "SELECT * FROM users WHERE email = '" + email + "' AND password = '" + password + "'"
cursor.execute(query)
```

Output review:

```text
Temuan 1, high: SQL injection di routes/login.py baris 4.
Input email berisi `' OR '1'='1` membuat query selalu benar, login tanpa kata sandi.
Perbaikan: pakai query berparameter.
```

```python
cursor.execute("SELECT * FROM users WHERE email = %s", (email,))
row = cursor.fetchone()
if row and check_password(password, row["password_hash"]):
    login(row)
```

Input: endpoint `GET /api/notes/{id}` tanpa cek pemilik.

Output review:

```text
Temuan 2, high: IDOR di GET /api/notes/{id}.
Akun A bisa membaca catatan akun B dengan mengganti ID di URL.
Perbaikan: cek note.user_id == current_user.id di server sebelum mengembalikan data.
```

## Yang tidak dihitung sebagai temuan

- Best practice yang hilang tanpa pelanggaran batas yang bisa dibuktikan.
- Perilaku deployment yang ditebak dan tidak ada di sumber.
- Dampak pada diri sendiri saja, tanpa korban lain.
- Crash parser tanpa dampak keamanan.

## Pelaporan

Perbaiki temuan murah langsung di sesi yang sama. Untuk temuan besar, buka GitHub Issue berjudul `security: ...` dengan langkah reproduksi. Jangan pernah uji sistem yang bukan milikmu.
