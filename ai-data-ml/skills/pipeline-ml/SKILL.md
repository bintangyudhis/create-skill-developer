---
name: pipeline-ml
description: "Membangun pipeline machine learning end to end: data ke fitur ke model ke evaluasi, dengan scikit-learn Pipeline supaya preprocessing dan model tidak terpisah. Pakai saat pengguna minta model klasifikasi atau regresi, contoh training, atau alur ML yang bisa diulang."
---

# Pipeline ML

Sumber: `scikit-learn/scikit-learn` (BSD-3-Clause, commit `d42ef1273969`), `mlflow/mlflow` (Apache-2.0, commit `89fa726fbc9c`), `dmlc/xgboost` (Apache-2.0, commit `6b3c4dee7c3c`), `lightgbm-org/LightGBM` (MIT, commit `1228277de809`). Detail skor ada di `CURATION.md`.

## 1. Pakai Pipeline, jangan preprocessing manual

Preprocessing yang ditulis manual di luar model rawan bocor: scaler dipasang di seluruh data sebelum split, lalu skor test jadi terlalu bagus dan palsu. `sklearn.pipeline.Pipeline` memasang scaler hanya pada data train di tiap fit, jadi tidak ada kebocoran.

```python
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

model = Pipeline(
    [
        ("scaler", StandardScaler()),
        ("clf", LogisticRegression(max_iter=1000, random_state=42)),
    ]
)
```

## 2. Split sebelum melihat model

Bagi data jadi train dan test sebelum melatih apa pun. Pakai `stratify` untuk klasifikasi supaya tiap kelas terwakili sama di kedua bagian. Pakai `random_state` tetap supaya split bisa diulang.

```python
from sklearn.model_selection import train_test_split

x_train, x_test, y_train, y_test = train_test_split(
    data.data, data.target, test_size=0.2, random_state=42, stratify=data.target
)
```

## 3. Contoh end to end yang benar-benar dijalankan

Contoh dari repo ini, `examples/pipeline/train_model.py`, memakai dataset Iris bawaan scikit-learn (150 baris, 4 fitur, 3 kelas). Hasil nyata dari menjalankan skrip itu di VM ini:

- Train: 120 baris, Test: 30 baris
- Akurasi test: 0.9333
- Confusion matrix:

```text
[[10  0  0]
 [ 0  9  1]
 [ 0  1  9]]
```

Dua baris salah klasifikasi, satu versicolor diprediksi virginica dan satu virginica diprediksi versicolor. Setosa diprediksi sempurna 10 dari 10. Hasil evaluasi lengkap tersimpan di `examples/pipeline/hasil-evaluasi.txt`.

## 4. Catat eksperimen

Tiap kali mengubah fitur, model, atau parameter, catat tiga hal: apa yang diubah, skor test, dan tanggal. MLflow dibuat untuk ini, dengan tracking run, parameter, metrik, dan artefak model. Untuk latihan kecil, berkas teks hasil evaluasi seperti di contoh repo ini sudah cukup. Untuk proyek yang lebih besar, pakai MLflow supaya riwayat eksperimen tidak hilang di chat atau ingatan.

## 5. Pilih model sesuai ukuran data

- Data kecil dan tabular (ratusan sampai ribuan baris): mulai dari LogisticRegression atau RandomForest. Cepat, mudah dijelaskan, dan sering cukup.
- Data tabular besar dengan banyak fitur: coba XGBoost atau LightGBM setelah baseline jalan. Keduanya terbukti dipakai luas dan aktif, tapi jangan langsung memakai keduanya sebelum baseline ada angkanya.
- Jangan memakai deep learning untuk data tabular kecil. Model besar pada data kecil hanya menghafal data train dan gagal di data baru.

## 6. Batas

- Contoh Iris di repo ini dites lolos dengan akurasi 0.9333, lihat `TESTED.md`. XGBoost, LightGBM, dan MLflow tracking masih untested karena tidak dipasang di VM ini, lihat `TESTED.md`.
- Akurasi 0.9333 pada 30 baris test bukan bukti model bagus secara umum. Intervalnya lebar dan dataset Iris mudah. Baca cara menilai hasil dengan benar di skill `evaluasi-model`.
- Jangan melatih model pada data yang bukan milikmu tanpa izin. Jangan memakai data pribadi orang lain sebagai contoh.
