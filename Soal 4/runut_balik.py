"""Soal 4: 0/1 knapsack dengan runut-balik, dibandingkan dengan algoritma tim."""
from algoritma import brute_force, greedy, branch_and_bound_detail

# Instansi dari data proyek (DAA-Project): ambil_sampel(n=5, seed=8)
NAMA = ["Ganyong kukus", "Kue thipan", "Enting-enting wijen", "Leunca buah", "Ketoprak"]
BERAT = [100, 247, 565, 33, 153]        # kkal
PROFIT = [0.8, 2.9, 18.2, 1.9, 7.9]     # g protein
KAPASITAS = 750


def runut_balik(berat, profit, kapasitas):
    """
    Pembangkit : x[k] = 1 lalu 0
    Pembatas   : total berat x[0..k] <= kapasitas
    Akar dan simpul yang dimatikan ikut dihitung.
    """
    n = len(berat)
    x = [0] * n
    hasil = {"x": [0] * n, "profit": 0, "berat": 0, "dibangkitkan": 1, "dimatikan": 0}

    def telusuri(k, total_berat, total_profit):
        if k == n:                                   # daun: vektor solusi lengkap
            if total_profit > hasil["profit"]:
                hasil.update(x=x[:], profit=total_profit, berat=total_berat)
            return
        for nilai in (1, 0):                         # fungsi pembangkit
            x[k] = nilai
            w = total_berat + nilai * berat[k]
            hasil["dibangkitkan"] += 1
            if w <= kapasitas:                       # fungsi pembatas
                telusuri(k + 1, w, total_profit + nilai * profit[k])
            else:
                hasil["dimatikan"] += 1
        x[k] = 0

    telusuri(0, 0, 0)
    return hasil


def cetak(nama_algoritma, x, total_profit, total_berat, hitungan):
    vektor = "".join(map(str, x))
    print(f"{nama_algoritma:<20} {vektor}  {total_profit:>5.1f} g  {total_berat:>4} kkal  {hitungan}")


if __name__ == "__main__":
    rb = runut_balik(BERAT, PROFIT, KAPASITAS)
    print(f"{'Algoritma':<20} {'X':<5}  {'protein':>7}  {'kalori':>9}  langkah/simpul")
    cetak("Runut-balik", rb["x"], rb["profit"], rb["berat"],
          f"{rb['dibangkitkan']} simpul ({rb['dimatikan']} dimatikan)")

    cetak("Brute Force", *brute_force(BERAT, PROFIT, KAPASITAS),
          f"{2 ** len(BERAT)} himpunan bagian")

    for strategi in ("profit", "weight", "density"):
        cetak(f"Greedy by {strategi}", *greedy(BERAT, PROFIT, KAPASITAS, strategi),
              f"{len(BERAT)} kandidat diperiksa")

    bb = branch_and_bound_detail(BERAT, PROFIT, KAPASITAS)
    cetak("Branch and Bound", bb["x"], bb["total_profit"], bb["total_berat"],
          f"{bb['simpul_dibangkitkan']} simpul ({bb['simpul_diekspansi']} diekspansi)")

    print("\nMakanan terpilih (runut-balik):",
          ", ".join(n for n, ambil in zip(NAMA, rb["x"]) if ambil))
