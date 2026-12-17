"""Rapikan berkas unduhan berdasarkan ekstensi.

Mode kering adalah default: hanya mencetak rencana. Tambahkan
flag --jalankan untuk benar-benar memindahkan berkas. Tidak pernah
menghapus berkas.

Pemakaian:
  python3 rapikan.py /tmp/contoh-unduhan
  python3 rapikan.py /tmp/contoh-unduhan --jalankan
"""

import argparse
import shutil
import sys
from pathlib import Path

FOLDER = {
    ".pdf": "Dokumen",
    ".txt": "Dokumen",
    ".md": "Dokumen",
    ".jpg": "Gambar",
    ".jpeg": "Gambar",
    ".png": "Gambar",
    ".mp4": "Video",
    ".zip": "Arsip",
}


def rencana(folder):
    hasil = []
    for berkas in sorted(folder.iterdir()):
        if berkas.is_file():
            tujuan = FOLDER.get(berkas.suffix.lower(), "Lainnya")
            hasil.append((berkas, folder / tujuan / berkas.name))
    return hasil


def main(argv=None):
    parser = argparse.ArgumentParser(description="Rapikan berkas berdasarkan ekstensi")
    parser.add_argument("folder", type=Path)
    parser.add_argument("--jalankan", action="store_true", help="Benar-benar pindahkan berkas")
    args = parser.parse_args(argv)
    if not args.folder.is_dir():
        print(f"Folder tidak ada: {args.folder}")
        return 1
    items = rencana(args.folder)
    if not items:
        print("Tidak ada berkas untuk dirapikan")
        return 0
    for asal, tujuan in items:
        print(f"{'Pindah' if args.jalankan else 'Rencana'}: {asal.name} ke {tujuan.parent.name}/")
    if not args.jalankan:
        print("Mode kering: tidak ada berkas yang dipindah. Tambahkan --jalankan untuk eksekusi.")
        return 0
    for asal, tujuan in items:
        tujuan.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(str(asal), str(tujuan))
    print(f"Selesai: {len(items)} berkas dipindah")
    return 0


if __name__ == "__main__":
    sys.exit(main())
