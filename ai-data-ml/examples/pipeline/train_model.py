"""Pipeline ML end to end: data ke fitur ke model ke evaluasi.

Dataset Iris dari scikit-learn, jadi tidak perlu unduh data dari internet.
Pipeline memakai StandardScaler lalu LogisticRegression. Split train dan test
di-stratify supaya tiap kelas terwakili sama di kedua bagian.

Jalankan dari root repo:

    python3 examples/pipeline/train_model.py

Keluaran: akurasi, laporan klasifikasi, dan confusion matrix di terminal.
"""

import os

from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler


def main():
    data = load_iris()
    x_train, x_test, y_train, y_test = train_test_split(
        data.data, data.target, test_size=0.2, random_state=42, stratify=data.target
    )
    print(f"Train: {len(x_train)} baris, Test: {len(x_test)} baris")
    print(f"Fitur: {list(data.feature_names)}")
    print(f"Kelas: {list(data.target_names)}")

    model = Pipeline(
        [
            ("scaler", StandardScaler()),
            ("clf", LogisticRegression(max_iter=1000, random_state=42)),
        ]
    )
    model.fit(x_train, y_train)
    prediksi = model.predict(x_test)

    akurasi = accuracy_score(y_test, prediksi)
    print(f"Akurasi test: {akurasi:.4f}")
    print("Laporan klasifikasi:")
    print(classification_report(y_test, prediksi, target_names=data.target_names))
    print("Confusion matrix (baris adalah label asli, kolom adalah prediksi):")
    print(confusion_matrix(y_test, prediksi))

    hasil = os.path.join(
        os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
        "examples",
        "pipeline",
        "hasil-evaluasi.txt",
    )
    with open(hasil, "w", encoding="utf-8") as f:
        f.write(f"Akurasi test: {akurasi:.4f}\n")
        f.write(classification_report(y_test, prediksi, target_names=data.target_names))
        f.write("Confusion matrix:\n")
        f.write(str(confusion_matrix(y_test, prediksi)))
        f.write("\n")
    print(f"Disimpan: {hasil}")


if __name__ == "__main__":
    main()
