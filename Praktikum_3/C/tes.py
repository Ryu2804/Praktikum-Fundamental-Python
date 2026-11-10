"""Generator + verifikator test data soal "Perjalanan Labubu".

Pemakaian (dari folder Praktikum_3/C):
    python tes.py            # generate 50 test ke perjalanan_labubu/data/secret + verifikasi
"""
import os
import random
import subprocess
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "solution"))
from sol import MOD, brute, dp_memo, dp_tabular  # noqa: E402

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "perjalanan_labubu", "data", "secret")
SOL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "solution", "sol.py")
TL_LIMIT = 0.9  # detik, diukur via subprocess (termasuk start interpreter)
EASY_MAX_CALLS = 200_000
HARD_MIN_CALLS = 10**12


def count_calls(n, k, c, trap):
    """Jumlah pemanggilan fungsi pada rekursi biasa (tanpa memo), dihitung eksak dengan DP."""
    c = min(c, n // k)
    nxt = [[1] * (c + 1) for _ in range(n + 3)]
    # nxt[pos][s] = banyak panggilan dari state (pos, s); pos > n atau jebakan = 1 panggilan
    for pos in range(n, -1, -1):
        for s in range(c + 1):
            if pos in trap or pos == n:
                nxt[pos][s] = 1
                continue
            total = 1 + nxt[pos + 1][s] + nxt[pos + 2][s]
            if s > 0:
                total += nxt[pos + k][s - 1] if pos + k <= n else 1
            nxt[pos][s] = total
    for s in range(c + 1):
        for pos in (n + 1, n + 2):
            nxt[pos][s] = 1
    return nxt[0][c] if 0 not in trap else 1


def fmt(n, k, c, traps):
    s = f"{n} {k} {c} {len(traps)}\n"
    if traps:
        s += " ".join(map(str, traps)) + "\n"
    return s


def rand_traps(rng, n, count, dup=False):
    pool = [p for p in range(1, n)]
    count = min(count, len(pool))
    t = rng.sample(pool, count)
    if dup and t:
        t += [rng.choice(t) for _ in range(rng.randint(1, 3))]
        rng.shuffle(t)
    return t


def build():
    rng = random.Random(20260511)
    cases = []

    # ---- Kelompok 1: longgar (20) ----
    easy = [
        (3, 3, 1, [2]),
        (8, 4, 2, [0]),
        (1, 3, 0, []),
        (1, 3, 5, [1]),
        (5, 3, 0, []),
        (5, 3, 1, []),
        (10, 3, 2, [4, 7]),
        (6, 10, 3, []),
        (12, 5, 0, [3]),
        (15, 4, 3, [15]),
        (9, 3, 1000, [3, 6]),
        (7, 3, 2, [1, 2, 3, 4, 5, 6]),
        (14, 3, 3, [5, 5, 9]),
    ]
    for n, k, c, t in easy:
        cases.append((n, k, c, t))
    while len(cases) < 20:
        n = rng.randint(8, 22)
        k = rng.randint(3, 9)
        c = rng.randint(0, 4)
        t = rand_traps(rng, n, rng.randint(0, 4), dup=(rng.random() < 0.3))
        cases.append((n, k, c, t))

    # ---- Kelompok 2: butuh memoisasi (25) ----
    hard = []
    while len(hard) < 24:
        n = rng.choice([60, 80, 100, 150, 200, 300, 400, 500, 600, 800, 900, 1000])
        k = rng.randint(3, min(1000, n))
        c = rng.choice([3, 5, 10, 50, 100, 300, 1000])
        density = rng.choice([0.0, 0.01, 0.03, 0.05, 0.1])
        t = rand_traps(rng, n, int(n * density), dup=(rng.random() < 0.3))
        if count_calls(n, k, c, set(t)) < HARD_MIN_CALLS:
            continue
        hard.append((n, k, c, t))
    hard.append((100, 5, 20, [100, 37]))  # jebakan di tujuan -> 0
    cases += hard

    # ---- Kelompok 3: edge optimasi (5) ----
    cases.append((1000, 3, 1000, []))
    cases.append((1000, 1000, 1000, []))
    cases.append((1000, 3, 1000, list(range(0, 1001))))
    cases.append((1000, 7, 1000, list(range(50, 1000, 50))))
    cases.append((1000, 4, 0, []))
    return cases


def main():
    os.makedirs(OUT, exist_ok=True)
    for f in os.listdir(OUT):
        os.remove(os.path.join(OUT, f))
    sys.setrecursionlimit(10000)
    cases = build()
    assert len(cases) == 50
    zeros = 0
    for i, (n, k, c, t) in enumerate(cases, 1):
        trap = frozenset(t)
        assert 1 <= n <= 1000 and 3 <= k <= 1000 and 0 <= c <= 1000 and len(t) <= n + 1
        assert all(0 <= j <= n for j in t)
        ans = dp_memo(n, k, c, trap)
        assert ans == dp_tabular(n, k, c, trap), f"tabular beda pada test {i}"
        calls = count_calls(n, k, c, trap)
        if i <= 20:
            assert calls <= EASY_MAX_CALLS, f"test {i} terlalu berat untuk rekursi biasa ({calls})"
            assert ans == brute(n, k, c, trap), f"brute beda pada test {i}"
        elif i <= 45:
            assert calls >= HARD_MIN_CALLS, f"test {i} masih bisa rekursi biasa ({calls})"
        zeros += ans == 0
        name = f"{i:02d}"
        with open(os.path.join(OUT, name + ".in"), "w", newline="\n") as fh:
            fh.write(fmt(n, k, c, t))
        with open(os.path.join(OUT, name + ".ans"), "w", newline="\n") as fh:
            fh.write(f"{ans}\n")
        t0 = time.time()
        res = subprocess.run([sys.executable, SOL], input=fmt(n, k, c, t), capture_output=True, text=True)
        dt = time.time() - t0
        assert res.stdout.strip() == str(ans), f"sol.py salah pada test {i}"
        assert dt <= TL_LIMIT, f"test {i} terlalu lambat: {dt:.2f}s"
        print(f"{name}: N={n} K={k} C={c} X={len(t)} ans={ans} calls={calls:.3g} t={dt:.3f}s")
    print("jawaban 0:", zeros)


if __name__ == "__main__":
    main()
