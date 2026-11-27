"""Generator + verifikator test data soal "Jelly Is Back".

Pemakaian (dari folder Praktikum_4/D):
    python3 tes.py   # generate 50 test ke jelly_is_back/data/secret + verifikasi
"""
import os
import random
import subprocess
import sys
import time

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "jelly_is_back", "data", "secret")
SOL = os.path.join(BASE, "solution", "sol.py")
TL_LIMIT = 0.9  # detik, diukur via subprocess (termasuk start interpreter)
UNREACHABLE = "Jelly meninggal kelaparan"

# Prioritas arah: Bawah (D) > Atas (U) > Kiri (L) > Kanan (R)
DIRS = (
    ("D", 1, 0),
    ("U", -1, 0),
    ("L", 0, -1),
    ("R", 0, 1),
)
DIR_DELTA = {ch: (dr, dc) for ch, dr, dc in DIRS}


def ref_solve(n, m, p, grid):
    """Referensi independen berbasis koordinat 2D (r, c) untuk verifikasi silang."""
    cp_id = {}
    idx = 0
    for r in range(n):
        for c in range(m):
            if grid[r][c] == "!":
                cp_id[(r, c)] = idx
                idx += 1
    assert idx == p, f"Jumlah '!' ({idx}) != P ({p})"

    full_mask = (1 << p) - 1
    visited = {}

    def get_vis(mask):
        arr = visited.get(mask)
        if arr is None:
            arr = bytearray(n * m)
            visited[mask] = arr
        return arr

    on_path = bytearray(n * m)
    on_path[0] = 1
    get_vis(0)[0] = 1

    stack = [[0, 0, 0, 0, 0]]  # [r, c, mask, parity, dir_idx]
    path = []

    while stack:
        top = stack[-1]
        d = top[4]
        if d == 4:
            on_path[top[0] * m + top[1]] = 0
            stack.pop()
            if path:
                path.pop()
            continue

        top[4] = d + 1
        ch_dir, dr, dc = DIRS[d]
        nr = top[0] + dr
        nc = top[1] + dc
        if not (0 <= nr < n and 0 <= nc < m):
            continue

        npos = nr * m + nc
        if on_path[npos]:
            continue

        cell = grid[nr][nc]
        parity = top[3]
        if cell == "!":
            nmask = top[2] | (1 << cp_id[(nr, nc)])
            nparity = parity ^ 1 if nmask != top[2] else parity
        elif (parity == 0 and cell == ".") or (parity == 1 and cell == "#"):
            nmask = top[2]
            nparity = parity
        else:
            continue

        vis = get_vis(nmask)
        if vis[npos]:
            continue
        vis[npos] = 1
        on_path[npos] = 1

        path.append(ch_dir)
        if nr == n - 1 and nc == m - 1 and nmask == full_mask:
            return "".join(path)

        stack.append([nr, nc, nmask, nparity, 0])

    return UNREACHABLE


def validate_path(n, m, p, grid, ans):
    """Simulasi penuh jawaban untuk memastikan rute 100% sah dan tidak mengulang petak."""
    if ans == UNREACHABLE:
        return
    r = c = 0
    seen = {(0, 0)}
    collected = set()
    for step_idx, ch in enumerate(ans, 1):
        assert ch in DIR_DELTA, f"Karakter arah invalid pada langkah {step_idx}: {ch!r}"
        dr, dc = DIR_DELTA[ch]
        nr, nc = r + dr, c + dc
        assert 0 <= nr < n and 0 <= nc < m, f"Keluar batas pada langkah {step_idx}: {(nr, nc)}"
        assert (nr, nc) not in seen, f"Mengulang petak {(nr, nc)} pada langkah {step_idx}"
        parity = len(collected) & 1
        cell = grid[nr][nc]
        if cell == "!":
            collected.add((nr, nc))
        elif parity == 0:
            assert cell == ".", f"Menabrak tembok '{cell}' (parity 0) di {(nr, nc)}"
        else:
            assert cell == "#", f"Menabrak tembok '{cell}' (parity 1) di {(nr, nc)}"
        seen.add((nr, nc))
        r, c = nr, nc

    assert len(collected) == p, f"Checkpoint terkumpul {len(collected)} != {p}"
    assert (r, c) == (n - 1, m - 1), f"Berakhir di {(r, c)}, bukan {(n - 1, m - 1)}"


def fmt(n, m, p, grid):
    return f"{n} {m}\n{p}\n" + "\n".join(grid) + "\n"


def carve_solvable_maze(rng, n, m, p, noise=0.05, open_pockets=0, dead_branches=0):
    """Bangun labirin N x M dengan tepat P checkpoint dan jalur sederhana multi-fase yang pasti valid.

    Setiap fase k (0..p) mengukir jalur sederhana pada grid dengan paritas k % 2,
    tanpa pernah tumpang tindih dengan sel yang sudah diukir pada fase sebelumnya.
    """
    # Pilih titik-titik jalur secara terstruktur per pita kolom/baris agar terjamin disjoint
    # Kita bagi grid menjadi p+1 strip horizontal atau vertikal secara acak, atau jalur ular.
    # Cara bersih & fleksibel: pilih p checkpoint di koordinat yang terpisah jelas,
    # lalu hubungkan secara berurutan memakai jalur Manhattan/berkelok pada zona bebas.
    # Lebih kuat lagi: bangun jalur sederhana panjang dari (0,0) ke (n-1,m-1) dulu,
    # lalu letakkan P checkpoint sepanjang jalur tersebut!
    # Pada segmen k (antara cp k-1 dan cp k):
    #   - sel segmen diisi '.' jika k % 2 == 0, atau '#' jika k % 2 == 1.
    #   - sel di luar jalur diisi lawan paritas dominan + noise agar ada percabangan/dead-end!

    # 1. Bangun jalur sederhana (simple path) dari (0,0) ke (n-1,m-1) dengan ular/acak terkendali
    # Gunakan baris-baris berjarak >= 2 agar ada ruang dinding di antara jalur ular
    path = [(0, 0)]
    used = {(0, 0)}

    # Buat beberapa belokan acak (waypoints) yang tetap monoton secara blok baris agar tidak self-intersect
    r, c = 0, 0
    # Tentukan jumlah zig-zag (harus ganjil/genap terkontrol agar berakhir di kanan bawah)
    max_stripes = max(1, min(12, (n - 1) // 2))
    stripes = rng.randint(1, max_stripes)
    # Pilih baris untuk belokan horizontal
    row_stops = sorted(rng.sample(range(0, n, 2), min(stripes, len(range(0, n, 2)))))
    if row_stops[0] != 0:
        row_stops = [0] + row_stops
    if row_stops[-1] != n - 1:
        # Pastikan jarak ke baris terakhir minimal 2 atau langsung sambung ke (n-1, m-1)
        if n - 1 - row_stops[-1] == 1 and len(row_stops) > 1:
            row_stops[-1] = n - 1
        else:
            row_stops.append(n - 1)

    go_right = True
    for i, target_r in enumerate(row_stops):
        # Turun vertikal ke target_r
        while r < target_r:
            r += 1
            path.append((r, c))
            used.add((r, c))
        # Gerak horizontal
        if i == len(row_stops) - 1:
            target_c = m - 1
        elif go_right:
            target_c = rng.randint(max(c, m // 2), m - 1)
        else:
            target_c = rng.randint(0, min(c, max(0, m // 2 - 1)))
        step = 1 if target_c >= c else -1
        while c != target_c:
            c += step
            path.append((r, c))
            used.add((r, c))
        go_right = not go_right

    assert path[0] == (0, 0) and path[-1] == (n - 1, m - 1)
    assert len(path) == len(used)
    assert len(path) >= p + 2, f"Path terlalu pendek ({len(path)}) untuk P={p}"

    # 2. Pilih P indeks checkpoint di sepanjang path (bukan indeks 0)
    # Kadang-kadang izinkan checkpoint di indeks terakhir (exit) pada kasus khusus, default: internal
    cp_indices = sorted(rng.sample(range(1, len(path) - 1), p))
    cp_set = {path[idx] for idx in cp_indices}

    # 3. Isi latar belakang: sel kosong diisi karakter dinding sesuai paritas segmen terdekat
    # Untuk kesederhanaan yang aman & kaya percabangan, isi background acak antara '#' dan '.'
    # sesuai rasio noise (default: dominan '#' agar fase 0 punya lorong bersih, tapi fase 1 terbuka!).
    # HATI-HATI: jangan sampai semua background '.' saat fase 1 (atau '#' saat fase 0) membentuk
    # lautan terbuka 1000x1000 yang membuat DFS mengeksplor 1 juta sel!
    # Solusi: beri dinding bergaris / pola checkerboard acak di luar jalur utama!
    grid = []
    for rr in range(n):
        row = []
        for cc in range(m):
            # Pola dinding bersekat: setiap baris/kolom kelipatan 2 cenderung terblokir salah satu paritas
            if (rr + cc) % 2 == 0:
                ch = "#" if rng.random() > noise else "."
            else:
                ch = "." if rng.random() > noise else "#"
            row.append(ch)
        grid.append(row)

    # 4. Ukir jalur utama per segmen dengan paritas yang tepat
    seg = 0
    cp_idx_set = set(cp_indices)
    for k, (rr, cc) in enumerate(path):
        if k in cp_idx_set:
            grid[rr][cc] = "!"
            seg += 1
        else:
            grid[rr][cc] = "." if (seg % 2 == 0) else "#"
    grid[0][0] = "."

    # 5. Tambahkan kantong terbuka (open pockets 2x2 / 3x2) di sekitar jalur untuk menguji DFS priority
    for _ in range(open_pockets):
        k = rng.randint(1, len(path) - 2)
        rr, cc = path[k]
        # Cari segmen k
        s = sum(1 for ci in cp_indices if ci < k)
        pass_ch = "." if (s % 2 == 0) else "#"
        for dr in range(-1, 2):
            for dc in range(-1, 2):
                nr, nc = rr + dr, cc + dc
                if 0 <= nr < n and 0 <= nc < m and (nr, nc) not in used:
                    grid[nr][nc] = pass_ch

    # 6. Tambahkan cabang buntu (dead-end branches) keluar dari jalur
    for _ in range(dead_branches):
        k = rng.randint(0, len(path) - 2)
        rr, cc = path[k]
        s = sum(1 for ci in cp_indices if ci < k)
        pass_ch = "." if (s % 2 == 0) else "#"
        length = rng.randint(2, max(2, min(15, min(n, m) // 2)))
        br, bc = rr, cc
        for _step in range(length):
            dr, dc = rng.choice([(1, 0), (-1, 0), (0, 1), (0, -1)])
            nr, nc = br + dr, bc + dc
            if 0 <= nr < n and 0 <= nc < m and (nr, nc) not in used:
                grid[nr][nc] = pass_ch
                br, bc = nr, nc

    return ["".join(row) for row in grid]


def build_serpentine_stress(n, m, p, solvable=True, end_at_cp=False):
    """Bangun labirin stress besar (hingga 1000 x 1000) dengan jalur ular panjang + sekat rapi."""
    # Isi latar belakang dengan pola pagar selang-seling agar tidak pernah ada lautan terbuka 10^6 sel
    row_a = ["#." * (m // 2) + ("#" if m % 2 else "")]
    row_b = [".#" * (m // 2) + ("." if m % 2 else "")]
    grid = [list(row_a[0] if r % 2 == 0 else row_b[0]) for r in range(n)]

    # Ukir jalur ular horizontal pada baris 0, 2, 4, ... (atau sebagian baris agar panjang ~50k-150k)
    step_row = max(2, n // 40)
    if step_row % 2 == 1:
        step_row += 1
    rows_used = list(range(0, n, step_row))
    if rows_used[-1] != n - 1:
        if n - 1 - rows_used[-1] == 1:
            rows_used[-1] = n - 1
        else:
            rows_used.append(n - 1)

    path = [(0, 0)]
    r, c = 0, 0
    go_right = True
    for i, tr in enumerate(rows_used):
        while r < tr:
            r += 1
            path.append((r, c))
        if i == len(rows_used) - 1:
            tc = m - 1
        else:
            tc = m - 1 if go_right else 0
        step = 1 if tc >= c else -1
        while c != tc:
            c += step
            path.append((r, c))
        go_right = not go_right

    assert path[0] == (0, 0) and path[-1] == (n - 1, m - 1)
    L = len(path)

    if end_at_cp:
        cp_indices = [int(L * (j + 1) / (p + 1)) for j in range(p - 1)] + [L - 1]
    else:
        cp_indices = [int(L * (j + 1) / (p + 1)) for j in range(p)]
    cp_set = set(cp_indices)

    seg = 0
    for k, (rr, cc) in enumerate(path):
        if k in cp_set:
            grid[rr][cc] = "!"
            seg += 1
        else:
            grid[rr][cc] = "." if (seg % 2 == 0) else "#"
    grid[0][0] = "."

    if not solvable:
        # Putus jalur tepat sebelum pintu keluar (dan pastikan tetangga (n-1,m-1) bukan jalan)
        final_block = "#" if (p % 2 == 0) else "."
        grid[n - 1][m - 1] = final_block
        if n >= 2:
            grid[n - 2][m - 1] = final_block
        if m >= 2:
            grid[n - 1][m - 2] = final_block

    return ["".join(row) for row in grid]


def build():
    rng = random.Random(20261127)
    cases = []

    # ---- Kelompok 1: Contoh soal & kasus dasar / edge cases (15) ----

    # 01: Contoh 1 dari soal (5 x 6, P = 2, hasil: RDRRRDDDR)
    cases.append((
        5, 6, 2,
        [
            "..####",
            "#...!#",
            "#.####",
            "#...!#",
            "#..#..",
        ],
    ))

    # 02: Minimum 5 x 5, P = 1, exit '#' berubah jadi '.' setelah 1 flip (solvable)
    cases.append((
        5, 5, 1,
        [
            "..###",
            "#.###",
            "#.!..",
            "#.##.",
            "#..##",
        ],
    ))

    # 03: Minimum 5 x 5, P = 1, exit '.' berubah jadi '#' setelah 1 flip (unreachable)
    cases.append((
        5, 5, 1,
        [
            "....#",
            "###.#",
            "###!#",
            "#####",
            "####.",
        ],
    ))

    # 04: 5 x 5, P = 1, checkpoint tepat di pintu keluar (4, 4)
    cases.append((
        5, 5, 1,
        [
            ".####",
            ".####",
            ".####",
            ".####",
            "....!",
        ],
    ))

    # 05: 5 x 5, P = 2, tes pembeda DFS vs BFS (ruang terbuka 2x3 di atas, DFS pilih D memutar)
    cases.append((
        5, 5, 2,
        [
            "...##",
            "...!#",
            "###.#",
            "##.!#",
            "###..",
        ],
    ))

    # 06: 6 x 6, P = 2, tes backtracking + no-revisit (cabang D ke checkpoint buntu, harus backtrack ke R)
    cases.append((
        6, 6, 2,
        [
            "..####",
            "#...!#",
            "#.####",
            "#.####",
            "#...!#",
            "#..#..",
        ],
    ))

    # 07: 6 x 6, P = 2, satu-satunya rute butuh mengulang petak -> harus Jelly meninggal kelaparan
    cases.append((
        6, 6, 2,
        [
            "....!#",
            "#####.",
            "#####.",
            "#####.",
            "##..##",
            "##!#..",
        ],
    ))

    # 08: 6 x 7, P = 3 (3 flips -> paritas ganjil di exit, exit harus '#')
    cases.append((
        6, 7, 3,
        [
            "....###",
            "###.!##",
            "#####.#",
            "###.!##",
            "###.###",
            "###.!##",
        ],
    ))

    # 09: 7 x 7, P = 4 (4 flips -> paritas genap di exit, exit '.')
    cases.append((
        7, 7, 4,
        [
            "...####",
            "##.!###",
            "###.###",
            "###!###",
            "###.###",
            "###.!##",
            "####.!.",
        ],
    ))

    # 10: 8 x 8, P = 5 (maksimum P = 5, solvable berliku)
    cases.append((8, 8, 5, carve_solvable_maze(rng, 8, 8, 5, noise=0.05, open_pockets=1, dead_branches=2)))

    # 11: 6 x 6, P = 2, Jelly melewati dekat (5,5) lebih awal sebelum semua checkpoint terkumpul
    cases.append((
        6, 6, 2,
        [
            ".#####",
            ".#####",
            ".###!#",
            ".###.#",
            "....!#",
            "####..",
        ],
    ))

    # 12: 5 x 5, P = 1, (0, 0) langsung terkurung tembok -> unreachable
    cases.append((
        5, 5, 1,
        [
            ".####",
            "#####",
            "##!##",
            "#####",
            "#####",
        ],
    ))

    # 13: 5 x 10, P = 2, persegi panjang horizontal (uji gerak L & U)
    cases.append((5, 10, 2, carve_solvable_maze(rng, 5, 10, 2, noise=0.08, open_pockets=1, dead_branches=2)))

    # 14: 10 x 5, P = 2, persegi panjang vertikal (uji gerak D & U)
    cases.append((10, 5, 2, carve_solvable_maze(rng, 10, 5, 2, noise=0.08, open_pockets=1, dead_branches=2)))

    # 15: 7 x 7, P = 5, salah satu checkpoint terisolasi -> unreachable
    g15 = [list(r) for r in carve_solvable_maze(rng, 7, 7, 4, noise=0.05)]
    # Taruh checkpoint ke-5 di sel terisolasi atau blokir pintu keluar
    placed = False
    for rr in range(1, 6):
        for cc in range(1, 6):
            if g15[rr][cc] != "!" and (rr, cc) != (0, 0) and (rr, cc) != (6, 6):
                g15[rr][cc] = "!"
                placed = True
                break
        if placed:
            break
    # Blokir pintu keluar pada paritas P=5 (ganjil -> '.' jadi dinding)
    g15[6][6] = "."
    cases.append((7, 7, 5, ["".join(r) for r in g15]))

    # ---- Kelompok 2: Kasus menengah terkonstruksi & acak (25) ----

    # 16-30: 15 kasus solvable ukuran 10..120, P = 1..5
    med_specs = [
        (10, 10, 1), (12, 12, 2), (15, 12, 3), (12, 18, 4), (16, 16, 5),
        (20, 25, 2), (25, 20, 3), (30, 30, 4), (35, 40, 5), (45, 35, 1),
        (50, 50, 3), (60, 45, 4), (70, 70, 5), (90, 80, 2), (120, 100, 5),
    ]
    for n, m, p in med_specs:
        while True:
            g = carve_solvable_maze(rng, n, m, p, noise=0.10, open_pockets=3, dead_branches=6)
            if ref_solve(n, m, p, g) != UNREACHABLE:
                cases.append((n, m, p, g))
                break

    # 31-35: 5 kasus menengah unsolvable (berbagai ukuran & P = 1..5)
    unsolv_specs = [(15, 15, 1), (25, 30, 2), (40, 40, 3), (65, 50, 4), (100, 100, 5)]
    for n, m, p in unsolv_specs:
        g = [list(row) for row in carve_solvable_maze(rng, n, m, p, noise=0.08, open_pockets=2, dead_branches=5)]
        # Pastikan exit tidak bisa dimasuki pada paritas p % 2
        block = "#" if (p % 2 == 0) else "."
        g[n - 1][m - 1] = block
        cases.append((n, m, p, ["".join(row) for row in g]))

    # 36-40: 5 kasus menengah padat percabangan & kantong terbuka (uji DFS priority + backtracking)
    dense_specs = [(20, 20, 3), (30, 25, 4), (40, 45, 5), (55, 60, 3), (80, 75, 4)]
    for n, m, p in dense_specs:
        while True:
            g = carve_solvable_maze(rng, n, m, p, noise=0.15, open_pockets=8, dead_branches=15)
            if ref_solve(n, m, p, g) != UNREACHABLE:
                cases.append((n, m, p, g))
                break

    # ---- Kelompok 3: Kasus besar & stress test hingga 1000 x 1000, P = 5 (10) ----

    # 41-44: Besar 300..600 solvable
    cases.append((300, 300, 2, build_serpentine_stress(300, 300, 2, solvable=True)))
    cases.append((400, 500, 3, build_serpentine_stress(400, 500, 3, solvable=True)))
    cases.append((500, 400, 4, build_serpentine_stress(500, 400, 4, solvable=True)))
    cases.append((600, 600, 5, build_serpentine_stress(600, 600, 5, solvable=True)))

    # 45: 1000 x 1000, P = 1, jalur ular panjang (uji batas rekursi / iterative DFS)
    cases.append((1000, 1000, 1, build_serpentine_stress(1000, 1000, 1, solvable=True)))

    # 46: 1000 x 1000, P = 2, solvable
    cases.append((1000, 1000, 2, build_serpentine_stress(1000, 1000, 2, solvable=True)))

    # 47: 1000 x 1000, P = 3 (paritas ganjil di exit), solvable
    cases.append((1000, 1000, 3, build_serpentine_stress(1000, 1000, 3, solvable=True)))

    # 48: 1000 x 1000, P = 5 (batas maksimum N, M, P), solvable
    cases.append((1000, 1000, 5, build_serpentine_stress(1000, 1000, 5, solvable=True)))

    # 49: 1000 x 1000, P = 5, unsolvable (uji dead-end besar tanpa TLE)
    cases.append((1000, 1000, 5, build_serpentine_stress(1000, 1000, 5, solvable=False)))

    # 50: 1000 x 1000, P = 4, checkpoint terakhir berada tepat di pintu keluar (999, 999)
    cases.append((1000, 1000, 4, build_serpentine_stress(1000, 1000, 4, solvable=True, end_at_cp=True)))

    return cases


def main():
    os.makedirs(OUT, exist_ok=True)
    for f in os.listdir(OUT):
        os.remove(os.path.join(OUT, f))

    cases = build()
    assert len(cases) == 50, f"Jumlah test harus 50, dapat {len(cases)}"

    solvable_cnt = 0
    unsolvable_cnt = 0
    max_t = 0.0

    for i, (n, m, p, grid) in enumerate(cases, 1):
        assert 5 <= n <= 1000 and 5 <= m <= 1000, f"Test {i}: ukuran ({n}, {m}) di luar batas"
        assert 1 <= p <= 5, f"Test {i}: P={p} di luar batas"
        assert len(grid) == n and all(len(row) == m for row in grid), f"Test {i}: dimensi grid tidak cocok"
        assert grid[0][0] == ".", f"Test {i}: Maze(0, 0) harus '.'"
        cp_count = sum(row.count("!") for row in grid)
        assert cp_count == p, f"Test {i}: jumlah '!' ({cp_count}) != P ({p})"
        assert all(set(row) <= {".", "#", "!"} for row in grid), f"Test {i}: karakter grid tidak valid"

        ans = ref_solve(n, m, p, grid)
        validate_path(n, m, p, grid, ans)

        if i == 1:
            assert ans == "RDRRRDDDR", f"Contoh 1 harus RDRRRDDDR, dapat {ans}"

        if ans == UNREACHABLE:
            unsolvable_cnt += 1
        else:
            solvable_cnt += 1

        inp = fmt(n, m, p, grid)
        name = f"{i:02d}"
        with open(os.path.join(OUT, name + ".in"), "w", newline="\n") as fh:
            fh.write(inp)
        with open(os.path.join(OUT, name + ".ans"), "w", newline="\n") as fh:
            fh.write(f"{ans}\n")

        t0 = time.time()
        res = subprocess.run([sys.executable, SOL], input=inp, capture_output=True, text=True)
        dt = time.time() - t0
        max_t = max(max_t, dt)
        assert res.returncode == 0, f"Test {i}: runtime error: {res.stderr}"
        assert res.stdout.strip() == ans, f"Test {i}: sol.py output mismatch!"
        assert dt <= TL_LIMIT, f"Test {i}: terlalu lambat: {dt:.3f}s > {TL_LIMIT}s"
        status = "UNREACHABLE" if ans == UNREACHABLE else f"len={len(ans)}"
        print(f"{name}: N={n:4d} M={m:4d} P={p} {status:12s} t={dt:.3f}s")

    print(f"Semua 50 test case berhasil dibuat dan diverifikasi! (solvable={solvable_cnt}, unreachable={unsolvable_cnt}, max_t={max_t:.3f}s)")


if __name__ == "__main__":
    main()
