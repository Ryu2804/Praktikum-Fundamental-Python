"""Generator + verifikator test data soal "Urutan Sebelum Kabut".

Pemakaian (dari folder Praktikum_4/A):
    python3 tes.py   # generate 50 test ke urutan_sebelum_kabut/data/secret + verifikasi
"""
import math
import os
import random
import subprocess
import sys
import time

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "urutan_sebelum_kabut", "data", "secret")
SOL = os.path.join(BASE, "solution", "sol.py")
TL_LIMIT = 0.9  # detik, diukur via subprocess (termasuk start interpreter)
DIRS = ("U", "D", "R", "L")


def int_solve(routes_raw, target):
    """Referensi eksak memakai kuadrat jarak Euclidean (integer penuh)."""
    records = []
    for idx, line in enumerate(routes_raw, 1):
        x = y = total = 0
        for tok in line.split():
            d = int(tok[:-1])
            ch = tok[-1]
            total += d
            if ch == "U":
                y += d
            elif ch == "D":
                y -= d
            elif ch == "R":
                x += d
            elif ch == "L":
                x -= d
            else:
                raise ValueError(f"Arah tidak valid: {ch}")
        records.append((total, x * x + y * y, idx))
    records.sort()
    for rank, rec in enumerate(records, 1):
        if rec[2] == target:
            return rank
    raise RuntimeError("Target tidak ditemukan")


def ref_solve(routes_raw, target):
    """Referensi independen memakai math.hypot untuk verifikasi silang."""
    records = []
    for idx, line in enumerate(routes_raw, 1):
        x = y = total = 0
        for tok in line.split():
            d = int(tok[:-1])
            ch = tok[-1]
            total += d
            if ch == "U":
                y += d
            elif ch == "D":
                y -= d
            elif ch == "R":
                x += d
            elif ch == "L":
                x -= d
            else:
                raise ValueError(f"Arah tidak valid: {ch}")
        records.append((total, math.hypot(x, y), idx))
    records.sort(key=lambda r: (r[0], r[1], r[2]))
    for rank, rec in enumerate(records, 1):
        if rec[2] == target:
            return rank
    raise RuntimeError("Target tidak ditemukan")


def fmt(routes_raw, target):
    return f"{len(routes_raw)}\n" + "\n".join(routes_raw) + f"\n{target}\n"


def rand_route(rng, min_inst=1, max_inst=50, min_step=1, max_step=100):
    m = rng.randint(min_inst, max_inst)
    return " ".join(f"{rng.randint(min_step, max_step)}{rng.choice(DIRS)}" for _ in range(m))


def build():
    rng = random.Random(20261126)
    cases = []

    # ---- Kelompok 1: contoh soal & kasus dasar (15) ----
    # 01: Contoh 1 dari soal
    cases.append((
        ["2U 2R 1D", "3U 2D", "2R 3U", "1U 2R", "2U 1R"],
        1,
    ))
    # 02: Contoh 2 dari soal (koordinat negatif & kembali ke asal)
    cases.append((
        ["2L 2R", "1U 3D", "4D"],
        2,
    ))
    # 03: N = 1, 1 instruksi
    cases.append((["1U"], 1))
    # 04: N = 1, banyak instruksi kembali ke (0,0)
    cases.append((["100U 100R 100D 100L"], 1))
    # 05: Semua rute identik -> murni tie-break indeks (cari yang terakhir)
    cases.append((["5U 3R", "5U 3R", "5U 3R", "5U 3R", "5U 3R"], 5))
    # 06: Total langkah sama, jarak berbeda, termasuk kembali ke (0,0)
    cases.append((
        ["5U 5D", "6U 4D", "10U", "5U 5R", "4L 6R"],
        1,
    ))
    # 07: Pythagorean tie: (3,4) vs (5,0) vs (-4,-3) -> total langkah berbeda vs sama
    # Total langkah sama = 7: (3,4)->dist=5, (4,3)->dist=5, (6,1)->dist=sqrt(37), (5,0) via 6R 1L->dist=5
    cases.append((
        ["3R 4U", "6R 1L", "4L 3D", "6U 1R", "3D 4L"],
        5,
    ))
    # 08: Multi-digit step (uji parsing bukan token[0])
    cases.append((
        ["10U", "2U 9D", "100L", "12R", "11D"],
        1,
    ))
    # 09: Urutan terbalik total langkah
    cases.append((
        ["10U", "9D", "8L", "7R", "6U", "5D", "4L", "3R", "2U", "1D"],
        1,
    ))
    # 10: Urutan sudah terurut
    cases.append((
        ["1U", "2D", "3L", "4R", "5U", "6D", "7L", "8R", "9U", "10D"],
        10,
    ))
    # 11: Semua kembali ke (0,0) dengan total langkah berbeda
    cases.append((
        ["10U 10D", "1R 1L", "5U 5R 5D 5L", "2U 2D", "100L 100R"],
        5,
    ))
    # 12: Jarak Euclidean sama dengan tanda koordinat berbeda (4 kuadran)
    cases.append((
        ["4U 3R", "4D 3R", "4D 3L", "4U 3L"],
        3,
    ))
    # 13: Banyak instruksi kecil vs 1 instruksi besar (total langkah sama)
    cases.append((
        ["10U", "1U 1U 1U 1U 1U 1U 1U 1U 1U 1U", "5U 5D", "2R 2L 6U"],
        2,
    ))
    # 14: Dua rute hampir sama jaraknya: (7,0) dist^2=49 vs (5,5) dist^2=50, total langkah sama = 10
    cases.append((
        ["5U 5R", "8U 1D 1L", "7U 1R 1L 1D"],
        1,
    ))
    # 15: Rute dengan 1 instruksi masing-masing, N=15, acak kecil
    r15 = [rand_route(rng, 1, 1, 1, 20) for _ in range(15)]
    cases.append((r15, rng.randint(1, 15)))

    # ---- Kelompok 2: acak menengah & tie-breaking padat (25) ----
    for i in range(15):
        n = rng.randint(10, 60)
        routes = [rand_route(rng, 1, 20, 1, 50) for _ in range(n)]
        target = rng.randint(1, n)
        cases.append((routes, target))

    # 10 kasus dengan banyak tie total langkah dan/atau jarak
    for i in range(10):
        n = rng.randint(20, 80)
        base_total = rng.choice([10, 20, 30, 50])
        routes = []
        for _ in range(n):
            rem = base_total if rng.random() < 0.7 else base_total + rng.randint(-2, 2)
            toks = []
            while rem > 0:
                step = rng.randint(1, min(rem, 10))
                toks.append(f"{step}{rng.choice(DIRS)}")
                rem -= step
            routes.append(" ".join(toks))
        target = rng.randint(1, n)
        cases.append((routes, target))

    # ---- Kelompok 3: batas maksimum & stress test (10) ----
    # 41-45: N = 100, 50 instruksi, langkah 1..100
    for _ in range(5):
        routes = [rand_route(rng, 50, 50, 1, 100) for _ in range(100)]
        cases.append((routes, rng.randint(1, 100)))

    # 46: N = 100, semua rute langkah maksimum (50 * 100 = 5000) searah berbeda
    routes46 = [" ".join(["100" + DIRS[i % 4]] * 50) for i in range(100)]
    cases.append((routes46, 100))

    # 47: N = 100, semua rute identik panjang maks (50 instruksi), target = 1
    routes47 = [" ".join(["100U 100D"] * 25) for _ in range(100)]
    cases.append((routes47, 1))

    # 48: N = 100, semua rute total langkah sama (5000) dengan variasi jarak
    routes48 = []
    for k in range(100):
        u_cnt = k % 26
        d_cnt = 25 - u_cnt
        r_cnt = (k * 7) % 26
        l_cnt = 25 - r_cnt
        toks = ["100U"] * u_cnt + ["100D"] * d_cnt + ["100R"] * r_cnt + ["100L"] * l_cnt
        rng.shuffle(toks)
        routes48.append(" ".join(toks))
    cases.append((routes48, 57))

    # 49: N = 100, jarak sangat dekat pada skala besar (5000)
    routes49 = [rand_route(rng, 45, 50, 80, 100) for _ in range(100)]
    cases.append((routes49, 100))

    # 50: N = 100, campuran 1 instruksi hingga 50 instruksi, target = 1
    routes50 = [rand_route(rng, 1, 50, 1, 100) for _ in range(100)]
    cases.append((routes50, 1))

    return cases


def main():
    os.makedirs(OUT, exist_ok=True)
    for f in os.listdir(OUT):
        os.remove(os.path.join(OUT, f))

    cases = build()
    assert len(cases) == 50, f"Jumlah test harus 50, dapat {len(cases)}"

    for i, (routes_raw, target) in enumerate(cases, 1):
        n = len(routes_raw)
        assert 1 <= n <= 100, f"Test {i}: N={n} di luar batas"
        assert 1 <= target <= n, f"Test {i}: X={target} di luar batas"
        for r in routes_raw:
            toks = r.split()
            assert 1 <= len(toks) <= 50, f"Test {i}: jumlah instruksi {len(toks)} di luar batas"
            for tok in toks:
                step = int(tok[:-1])
                assert 1 <= step <= 100 and tok[-1] in DIRS, f"Test {i}: token invalid {tok}"

        ans = int_solve(routes_raw, target)
        ref = ref_solve(routes_raw, target)
        assert ans == ref, f"Test {i}: int_solve={ans} != ref={ref}"

        inp = fmt(routes_raw, target)
        name = f"{i:02d}"
        with open(os.path.join(OUT, name + ".in"), "w", newline="\n") as fh:
            fh.write(inp)
        with open(os.path.join(OUT, name + ".ans"), "w", newline="\n") as fh:
            fh.write(f"{ans}\n")

        t0 = time.time()
        res = subprocess.run([sys.executable, SOL], input=inp, capture_output=True, text=True)
        dt = time.time() - t0
        assert res.returncode == 0, f"Test {i}: runtime error: {res.stderr}"
        assert res.stdout.strip() == str(ans), f"Test {i}: sol.py={res.stdout.strip()} != {ans}"
        assert dt <= TL_LIMIT, f"Test {i}: terlalu lambat: {dt:.2f}s"
        print(f"{name}: N={n:3d} X={target:3d} ans={ans:3d} t={dt:.3f}s")

    print("Semua 50 test case berhasil dibuat dan diverifikasi!")


if __name__ == "__main__":
    main()
