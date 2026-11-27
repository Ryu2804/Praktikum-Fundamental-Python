"""Generator + verifikator test data soal "Flower in a Hurricane".

Pemakaian (dari folder Praktikum_4/B):
    python3 tes.py          # generate 50 test ke flower_in_a_hurricane/data/secret + verifikasi sol.py
    python3 tes.py --tle    # sekaligus pastikan submissions/time_limit_exceeded/* benar-benar TLE
"""
import bisect
import os
import random
import subprocess
import sys
import time

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "flower_in_a_hurricane", "data", "secret")
SOL = os.path.join(BASE, "solution", "sol.py")
TLE_DIR = os.path.join(BASE, "submissions", "time_limit_exceeded")
TL_LIMIT = 0.9  # detik, diukur via subprocess (termasuk start interpreter)
TLE_KILL = 1.0  # = time limit soal; submission naif harus melewatinya pada test pembunuhnya
LIM = 10**9
MISS = "Ora Ketemu Cak!"


# ---------------------------------------------------------------- referensi
def nearest(C, x):
    j = bisect.bisect_left(C, x)
    if j == len(C):
        return j - 1
    if j == 0:
        return 0
    return j - 1 if x - C[j - 1] <= C[j] - x else j


def ref_solve(C, books, queries):
    """Referensi cepat: bisect + dict per posko (independen dari sol.py)."""
    where = [{a: j + 1 for j, a in enumerate(b)} for b in books]
    out = []
    for x in queries:
        p = nearest(C, x)
        k = where[p].get(x)
        out.append(f"{p + 1} {k}" if k else f"{MISS} {p + 1}")
    return out


def brute_solve(C, books, queries):
    """Referensi O(K*Q) persis seperti cerita, untuk test kecil."""
    out = []
    for x in queries:
        p = 0
        for i in range(len(C)):
            if abs(C[i] - x) < abs(C[p] - x):
                p = i
        k = 0
        for j, a in enumerate(books[p]):
            if a == x:
                k = j + 1
                break
        out.append(f"{p + 1} {k}" if k else f"{MISS} {p + 1}")
    return out


def validate(C, books, queries):
    K = len(C)
    assert 1 <= K <= 10**5, f"K={K}"
    assert 1 <= len(queries) <= 10**5, f"Q={len(queries)}"
    assert all(C[i] < C[i + 1] for i in range(K - 1)), "C tidak strictly increasing"
    assert sum(len(b) for b in books) <= 10**6, "total M > 1e6"
    seen = set()
    for i, b in enumerate(books):
        assert 1 <= len(b) <= 1000, f"M_{i + 1}={len(b)}"
        for a in b:
            assert -LIM <= a <= LIM and a not in seen, f"A={a} invalid/duplikat"
            seen.add(a)
            assert nearest(C, a) == i, f"A={a} tidak terdaftar di posko terdekat"
    assert all(-LIM <= c <= LIM for c in C)
    assert all(-LIM <= x <= LIM for x in queries)


# ---------------------------------------------------------------- generator
def region(C, i):
    """Rentang integer [lo, hi] yang dimiliki posko i (seri -> posko kiri)."""
    lo = -LIM if i == 0 else (C[i - 1] + C[i]) // 2 + 1
    hi = LIM if i == len(C) - 1 else (C[i] + C[i + 1]) // 2
    return lo, hi


def make_C(rng, K, gmin, gmax, even=False):
    gaps = [rng.randint(gmin, gmax) for _ in range(K - 1)]
    if even:
        gaps = [g + (g & 1) for g in gaps]
    span = sum(gaps)
    assert span <= 2 * LIM, "gap terlalu besar"
    start = rng.randint(-LIM, LIM - span)
    C = [start]
    for g in gaps:
        C.append(C[-1] + g)
    return C


def make_books(rng, C, Ms, edge=0.3, local=None):
    """Isi buku tiap posko dengan M_i bangunan valid, urutan acak.

    edge: peluang memasukkan titik batas (hi = titik tengah seri, lo, dan C_i).
    local: jika diisi, bangunan diambil dalam jarak `local` dari posko.
    """
    books = []
    for i, m in enumerate(Ms):
        lo, hi = region(C, i)
        if local is not None:
            lo, hi = max(lo, C[i] - local), min(hi, C[i] + local)
        assert hi - lo + 1 >= m, f"region posko {i + 1} terlalu sempit"
        pick = set()
        for v in (hi, lo, C[i]):
            if len(pick) < m and rng.random() < edge:
                pick.add(v)
        while len(pick) < m:
            pick.add(rng.randint(lo, hi))
        b = list(pick)
        rng.shuffle(b)
        books.append(b)
    return books


def miss_in_region(rng, C, owned, i, tries=30):
    lo, hi = region(C, i)
    lo, hi = max(lo, C[i] - 3000), min(hi, C[i] + 3000)
    for _ in range(tries):
        v = rng.randint(lo, hi)
        if v not in owned:
            return v
    for v in (region(C, i)[0], region(C, i)[1], C[i]):
        if v not in owned:
            return v
    return None


def make_queries(rng, C, books, Q, hit=0.5, last=0.0, idx_pick=None, far=0.0, mid=0.0):
    """Campuran paket: ditemukan, salah alamat dalam region, titik seri, luar jangkauan."""
    K = len(C)
    owned = set()
    for b in books:
        owned.update(b)
    pick = idx_pick or (lambda: rng.randrange(K))
    qs = []
    while len(qs) < Q:
        r = rng.random()
        i = pick()
        if r < hit:
            b = books[i]
            qs.append(b[-1] if rng.random() < last else rng.choice(b))
        elif r < hit + far:
            qs.append(rng.choice((-LIM, LIM, rng.randint(-LIM, C[0]), rng.randint(C[-1], LIM))))
        elif r < hit + far + mid and i + 1 < K:
            qs.append((C[i] + C[i + 1]) // 2 + rng.choice((0, 0, 1)))
        else:
            v = miss_in_region(rng, C, owned, i)
            if v is not None:
                qs.append(v)
    return qs


def build():
    rng = random.Random(20261127)
    cases = []  # (C, books, queries, set nama submission TLE yang wajib terbunuh)

    def add(C, books, queries, kills=()):
        cases.append((C, books, queries, set(kills)))

    # ---- Kelompok 1: contoh & edge case (01-15) ----
    # 01-02: contoh soal
    add([10, 30, 50], [[8, 9, 11, 12], [27, 28, 31, 32, 35], [48, 49, 51]], [9, 32, 20, 51])
    add([0, 10], [[-3, 5], [12, 6]], [5, 6, -100, 100])
    # 03: K = 1, M = 1, bangunan tepat di posko
    add([0], [[0]], [0, 1, -1, LIM, -LIM])
    # 04: K = 1, semua paket pasti ke posko 1 (ekstrem +-1e9)
    add([7], [[LIM, -LIM, 7, 8, 6]], [LIM, -LIM, 6, 7, 8, 9, 0, LIM - 1, -LIM + 1])
    # 05: titik seri tepat di tengah dua posko -> milik posko kiri
    C = [0, 10, 20, 30, 40]
    add(C, [[5, 0], [15, 11], [25], [35, 31], [45, 40]],
        [5, 6, 15, 16, 25, 26, 35, 36, 45, 20, 21, 19])
    # 06: bangunan tepat di posisi posko & paket ke posisi posko yang tidak terdaftar
    C = [-50, -20, 0, 20, 50]
    add(C, [[-50, -60], [-30], [0, 1], [21], [50, 51]],
        [-50, -20, 0, 20, 50, -35, -10, 10, 35])
    # 07: ujung koordinat, tengah = 0 milik posko 1
    add([-LIM, LIM], [[-LIM, 0, -1], [LIM, 1]], [0, 1, -1, LIM, -LIM, 2, -2])
    # 08: gap ganjil (tidak ada seri)
    add([0, 11], [[5, 0, 1], [6, 11, 10]], [5, 6, 0, 11, 4, 7, -1, 12])
    # 09: semua koordinat negatif
    C = [-900, -700, -500, -300]
    add(C, [[-950, -801], [-799, -600], [-599, -401], [-399, -1]],
        [-800, -801, -600, -601, -400, -401, -1, 0, -LIM, -950])
    # 10: posko berurutan (C, C+1, ...) -> region tiap posko cuma satu titik
    C = list(range(100, 120))
    books = [[c] for c in C]
    books[0].append(99)
    books[-1].append(120)
    add(C, books, [rng.randint(95, 125) for _ in range(60)])
    # 11: semua paket di luar jangkauan posko (jauh ke barat/timur)
    C = [-5, 0, 5]
    add(C, [[-6, -8], [1, -1], [6, 9]], [-LIM, LIM, -LIM + 1, LIM - 1, -100, 100] * 5)
    # 12: paket yang sama berulang kali
    C = [0, 100]
    add(C, [[50, 1, 2, 3], [51, 99, 150]], [50, 51, 150, 49, 50, 51, 75] * 20)
    # 13: buku tidak terurut (urutan k = urutan di buku, bukan urutan sorting)
    C = [0, 1000]
    b1 = list(range(-400, 500, 7))
    b2 = list(range(501, 1500, 9))
    rng.shuffle(b1)
    b2.reverse()
    add(C, [b1, b2], [b1[0], b1[-1], b2[0], b2[-1], 500, 501, 499] + rng.sample(b1 + b2, 40))
    # 14: M_i = 1000 dan paket ke halaman terakhir/pertama
    C = [0]
    b = list(range(-500, 500))
    rng.shuffle(b)
    add(C, [b], [b[-1], b[0], b[499], 500, -501])
    # 15: banyak posko dengan gap genap, semua paket di titik seri
    C = make_C(rng, 30, 2, 40, even=True)
    books = make_books(rng, C, [1] * 30, edge=0.9)
    add(C, books, [(C[i] + C[i + 1]) // 2 + d for i in range(29) for d in (-1, 0, 1)])

    # ---- Kelompok 2: acak kecil, diverifikasi brute force (16-30) ----
    for _ in range(15):
        K = rng.randint(1, 40)
        Ms = [rng.randint(1, 8) for _ in range(K)]
        C = make_C(rng, K, 2, 60, even=rng.random() < 0.5)
        Ms = [min(m, (region(C, i)[1] - region(C, i)[0] + 1)) for i, m in enumerate(Ms)]
        books = make_books(rng, C, Ms, edge=0.5)
        Q = rng.randint(1, 200)
        add(C, books, make_queries(rng, C, books, Q, hit=0.5, far=0.1, mid=0.2))

    # ---- Kelompok 3: acak menengah (31-38) ----
    for t in range(8):
        K = rng.randint(500, 5000)
        C = make_C(rng, K, 1000, 300000, even=t % 2 == 0)
        Ms = [rng.randint(1, 50) for _ in range(K)]
        books = make_books(rng, C, Ms, edge=0.4)
        add(C, books, make_queries(rng, C, books, rng.randint(1000, 20000), hit=0.5, far=0.05, mid=0.15))

    # ---- Kelompok 4: pembunuh linear search (39-50) ----
    ALL_LP = ("linear_posko.py", "linear_posko_break.py", "linear_posko_break_east.py")
    ALL_LB = ("linear_buku.py", "list_index.py")
    K = 10**5

    # 39: K = Q = 1e5, paket acak merata (campuran ketemu & salah alamat)
    C = make_C(rng, K, 2, 20000)
    books = make_books(rng, C, [1] * K, edge=0.5)
    add(C, books, make_queries(rng, C, books, 10**5, hit=0.5, mid=0.1), ALL_LP)

    # 40: semua paket di ujung timur -> scan dari barat mati
    C = make_C(rng, K, 2, 20000)
    books = make_books(rng, C, [1] * K, edge=0.5)
    east = lambda: rng.randrange(K - 200, K)
    add(C, books, make_queries(rng, C, books, 10**5, hit=0.5, idx_pick=east), ALL_LP[:2])

    # 41: semua paket di ujung barat -> scan dari timur mati
    C = make_C(rng, K, 2, 20000)
    books = make_books(rng, C, [1] * K, edge=0.5)
    west = lambda: rng.randrange(0, 200)
    add(C, books, make_queries(rng, C, books, 10**5, hit=0.5, idx_pick=west), (ALL_LP[0], ALL_LP[2]))

    # 42: semua paket di posko tengah -> scan dua arah sama-sama mati
    C = make_C(rng, K, 2, 20000)
    books = make_books(rng, C, [1] * K, edge=0.5)
    middle = lambda: rng.randrange(K // 2 - 2000, K // 2 + 2000)
    add(C, books, make_queries(rng, C, books, 10**5, hit=0.4, idx_pick=middle), ALL_LP)

    # 43: paket bolak-balik +-1e9 (ke posko 1 dan posko K), semua salah alamat
    C = make_C(rng, K, 2, 19000)
    books = make_books(rng, C, [1] * K, edge=0.0, local=1)
    add(C, books, [LIM if i % 2 else -LIM for i in range(10**5)], ALL_LP)

    # 44: gap genap & semua paket tepat di titik seri, K = 1e5
    C = make_C(rng, K, 2, 20000, even=True)
    books = make_books(rng, C, [1] * K, edge=0.9)
    qs = []
    while len(qs) < 10**5:
        i = rng.randrange(K // 4, 3 * K // 4)
        qs.append((C[i] + C[i + 1]) // 2)
    add(C, books, qs, ALL_LP)

    # 45: K = 100, M = 1000, semua paket ke halaman terakhir buku -> scan buku mati
    C = make_C(rng, 100, 10**6, 10**7)
    books = make_books(rng, C, [1000] * 100, edge=0.0)
    add(C, books, [books[rng.randrange(100)][-1] for _ in range(10**5)], ALL_LB)

    # 46: K = 100, M = 1000, semua paket salah alamat dalam region -> scan penuh buku
    C = make_C(rng, 100, 10**6, 10**7)
    books = make_books(rng, C, [1000] * 100, edge=0.0)
    add(C, books, make_queries(rng, C, books, 10**5, hit=0.0), ALL_LB[:1])

    # 47: K = 2, M = 1000, paket bergantian halaman terakhir & salah alamat
    C = [-LIM // 2, LIM // 2]
    books = make_books(rng, C, [1000, 1000], edge=0.0)
    owned = set(books[0]) | set(books[1])
    qs = []
    for i in range(10**5):
        if i % 2:
            qs.append(books[i % 4 // 2][-1])
        else:
            v = rng.randint(-LIM, LIM)
            while v in owned:
                v = rng.randint(-LIM, LIM)
            qs.append(v)
    add(C, books, qs, ALL_LB[:1])

    # 48: total M = 1e6 (K = 1000, M = 1000), halaman akhir + salah alamat -> I/O maksimum
    C = make_C(rng, 1000, 10**5, 10**6)
    books = make_books(rng, C, [1000] * 1000, edge=0.3)
    add(C, books, make_queries(rng, C, books, 10**5, hit=0.95, last=1.0, far=0.02), ALL_LB)

    # 49: total M = 1e6 (K = 1e5, M = 10), paket acak di seluruh posko
    C = make_C(rng, K, 22, 20000, even=True)
    books = make_books(rng, C, [10] * K, edge=0.5)
    add(C, books, make_queries(rng, C, books, 10**5, hit=0.6, mid=0.2), ALL_LP)

    # 50: K = 1e5 dengan M_i bervariasi 1..1000 (total 1e6), paket ke posko bernomor besar
    Ms = [1] * K
    extra = 10**6 - K
    heavy = rng.sample(range(K // 2, K), 1100)
    for h in heavy:
        add_m = min(999, extra)
        Ms[h] += add_m
        extra -= add_m
        if extra == 0:
            break
    C = make_C(rng, K, 2002, 20000)
    books = make_books(rng, C, Ms, edge=0.3)
    big = [i for i in range(K) if Ms[i] > 1]
    add(C, books, make_queries(rng, C, books, 10**5, hit=0.95, last=1.0,
                               idx_pick=lambda: rng.choice(big)), ALL_LP + ALL_LB)

    return cases


def fmt(C, books, queries):
    parts = [str(len(C))]
    for c, b in zip(C, books):
        parts.append(f"{c} {len(b)}")
        parts.append(" ".join(map(str, b)))
    parts.append(str(len(queries)))
    parts.extend(map(str, queries))
    return "\n".join(parts) + "\n"


def run(path, inp, timeout=None):
    t0 = time.time()
    try:
        res = subprocess.run([sys.executable, path], input=inp, capture_output=True,
                             text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return None, time.time() - t0
    assert res.returncode == 0, f"{path}: runtime error: {res.stderr}"
    return res.stdout, time.time() - t0


def main():
    check_tle = "--tle" in sys.argv
    os.makedirs(OUT, exist_ok=True)
    for f in os.listdir(OUT):
        os.remove(os.path.join(OUT, f))

    cases = build()
    assert len(cases) == 50, f"Jumlah test harus 50, dapat {len(cases)}"

    tle_subs = sorted(f for f in os.listdir(TLE_DIR) if f.endswith(".py"))
    killed = {s: 0 for s in tle_subs}
    max_t = 0.0

    for i, (C, books, queries, kills) in enumerate(cases, 1):
        validate(C, books, queries)
        ans = ref_solve(C, books, queries)
        if len(C) * len(queries) <= 10**6:
            assert ans == brute_solve(C, books, queries), f"Test {i}: ref != brute"
        if i == 1:
            assert ans == ["1 2", "2 4", f"{MISS} 1", "3 3"], "Contoh 1 salah"
        if i == 2:
            assert ans == ["1 2", "2 2", f"{MISS} 1", f"{MISS} 2"], "Contoh 2 salah"

        ans_txt = "\n".join(ans) + "\n"
        inp = fmt(C, books, queries)
        name = f"{i:02d}"
        with open(os.path.join(OUT, name + ".in"), "w", newline="\n") as fh:
            fh.write(inp)
        with open(os.path.join(OUT, name + ".ans"), "w", newline="\n") as fh:
            fh.write(ans_txt)

        out, dt = run(SOL, inp)
        max_t = max(max_t, dt)
        assert out.split("\n") == ans_txt.split("\n"), f"Test {i}: sol.py output mismatch!"
        assert dt <= TL_LIMIT, f"Test {i}: terlalu lambat: {dt:.3f}s > {TL_LIMIT}s"
        misses = sum(a.startswith(MISS) for a in ans)
        line = (f"{name}: K={len(C):6d} sumM={sum(map(len, books)):7d} Q={len(queries):6d} "
                f"miss={misses:6d} t={dt:.3f}s")

        if check_tle and kills:
            tags = []
            for s in sorted(kills):
                out2, dt2 = run(os.path.join(TLE_DIR, s), inp, timeout=TLE_KILL)
                assert out2 is None, f"Test {i}: {s} TIDAK TLE ({dt2:.2f}s)"
                killed[s] += 1
                tags.append(s[:-3])
            line += "  TLE: " + ",".join(tags)
        print(line)

    if check_tle:
        for s, n in killed.items():
            assert n > 0, f"{s} tidak terbunuh test mana pun"
        print("Terbunuh:", ", ".join(f"{s}={n}" for s, n in killed.items()))
    print(f"Semua 50 test case berhasil dibuat dan diverifikasi! (max_t={max_t:.3f}s)")


if __name__ == "__main__":
    main()
