import subprocess
import sys
from pathlib import Path

from interpolation_search import interpolation_search

P = [12, 19, 27, 33, 41, 48, 56, 62, 70, 77, 85, 93]
Q = [2, 3, 5, 6, 8, 9, 11, 12, 14, 15, 17, 2048]
FOLDER = Path(__file__).resolve().parent


def jalankan_kode_asli(A, K):
    """Dijalankan di proses terpisah supaya perulangan tak berhenti bisa diputus."""
    perintah = f"from kode_asli import interpolation_search as f; print(f({A}, {K}))"
    try:
        hasil = subprocess.run([sys.executable, "-c", perintah], cwd=FOLDER,
                               capture_output=True, text=True, timeout=2)
    except subprocess.TimeoutExpired:
        return "tidak selesai dalam 2 detik (perulangan tak berhenti)"
    if hasil.returncode != 0:
        return "error: " + hasil.stderr.strip().splitlines()[-1]
    return "mengembalikan " + hasil.stdout.strip()


print("== Kode asli: pemicu tiap bug ==")
for label, A, K in [("Baris 3, K=200 di P", P, 200),
                    ("Baris 4, K=5 di [5]", [5], 5),
                    ("Baris 8, K=5 di Q  ", Q, 5)]:
    print(f"{label} -> {jalankan_kode_asli(A, K)}")

print("\n== Kode perbaikan (indeks mulai dari 0) ==")
for label, A, K, harapan in [("KP=93 di P        ", P, 93, 11),
                             ("KQ=5 di Q         ", Q, 5, 2),
                             ("K=50 (tidak ada)  ", P, 50, -1),
                             ("K=200 di P        ", P, 200, -1),
                             ("K=5 di [5]        ", [5], 5, 0)]:
    hasil = interpolation_search(A, K)
    print(f"{label} -> {hasil}  {'OK' if hasil == harapan else 'SALAH'}")
