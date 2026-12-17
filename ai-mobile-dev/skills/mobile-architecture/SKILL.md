---
name: mobile-architecture
description: Rancang arsitektur aplikasi mobile dengan MVVM dan clean architecture: pembagian UI, domain, dan data layer, state management, navigasi, dan repository. Pakai saat merancang modul baru, saat kode UI mulai mencampur logika bisnis dan akses data, atau saat memilih pola state dan navigasi untuk satu fitur.
---

# Arsitektur Aplikasi Mobile

Referensi utama: Now in Android dari Google, repo `android/nowinandroid`, lisensi Apache 2.0, commit `2982e63cb691ad49cd009aab43dc206fee6699c2`. Pola di bawah mengikuti struktur repo itu, bukan karangan baru.

## Prinsip

1. UI hanya menampilkan state dan meneruskan event. UI tidak memanggil API langsung.
2. Domain berisi model dan aturan bisnis. Domain tidak tahu Android, Flutter, atau React Native.
3. Data layer berisi repository, sumber lokal, dan sumber remote. Repository adalah satu-satunya jalan UI ke data.
4. Satu layar satu state. State ditulis sebagai satu objek, bukan banyak variabel lepas.

## Lapisan

```text
UI (screen dan ViewModel)
  -> Domain (use case dan model)
    -> Data (repository, local, remote)
```

Arus data satu arah: event naik dari UI ke ViewModel, state turun dari ViewModel ke UI.

## State management

### Android (Kotlin dan Compose)

- ViewModel memegang `StateFlow` dengan satu data class state per layar.
- State minimal berisi tiga hal: data, status loading, dan pesan error.
- Contoh state:

```kotlin
data class HomeUiState(
    val notes: List<Note> = emptyList(),
    val isLoading: Boolean = false,
    val errorMessage: String? = null
)
```

- UI membaca state dengan `collectAsStateWithLifecycle`.
- Jangan memakai `MutableState` lepas di lima tempat untuk satu layar.

### Flutter

- Satu controller atau notifier per layar, memakai `ChangeNotifier`, `Riverpod`, atau `Bloc`. Pilih satu dan pakai konsisten di seluruh aplikasi.
- State juga satu objek per layar, bukan banyak `setState` lepas.

### React Native

- Satu store per fitur dengan Zustand atau Redux Toolkit. Pilih satu.
- State server (data dari API) dipisah dari state UI (filter, tab aktif).

## Navigasi

- Satu graf navigasi per aplikasi. Tiap layar punya rute bernama.
- Layar tidak memanggil layar lain langsung. Layar mengirim event ke ViewModel atau navigator.
- Argumen rute hanya ID atau data kecil. Objek besar diambil ulang dari repository di layar tujuan.
- Deep link didaftar di satu tempat dan dites satu per satu.

## Data layer

- Repository punya interface di domain dan implementasi di data.
- Repository memutuskan sumber: cache lokal dulu, remote kalau cache kosong atau kedaluwarsa.
- Remote memakai Retrofit (Android), Dio (Flutter), atau fetch dengan typed client (React Native).
- Lokal memakai Room (Android), Drift atau SQLite (Flutter), atau MMKV dan SQLite (React Native).
- Semua panggilan jaringan memakai timeout dan dibungkus hasil sukses atau gagal, bukan exception mentah ke UI.

## Contoh input ke output

Input:

```text
Pakai skill mobile-architecture. Rancang modul daftar catatan
dengan simpan lokal dan sinkron ke API.
```

Output yang benar:

```text
Lapisan:
- UI: NotesScreen, NotesViewModel, NotesUiState
- Domain: Note, NoteRepository (interface), GetNotesUseCase
- Data: NoteRepositoryImpl, NoteDao (Room), NoteApi (Retrofit)

State:
- NotesUiState(notes, isLoading, errorMessage)

Alur:
- NotesViewModel memanggil GetNotesUseCase saat layar dibuka
- Repository membaca Room dulu, lalu sinkron dari API di latar
- Navigasi: rute notes dan notes/{id}, argumen hanya ID

Yang belum diputuskan dan butuh jawabanmu:
- Batas umur cache sebelum sinkron ulang
```

## Tanda arsitektur rusak

- Composable atau widget memanggil API langsung
- ViewModel mengimpor kelas Android seperti Context untuk logika bisnis
- Satu layar membaca lima state terpisah yang bisa saling bertentangan
- Repository diakses dari UI tanpa lewat ViewModel atau controller
