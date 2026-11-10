# Editorial: Perjalanan Labubu

## Hints

<details>
<summary>Hint 1: Clue awal</summary>

Banyaknya cara mencapai petak $N$ dari petak $0$ bisa dipecah menjadi submasalah: "ada berapa cara mencapai $N$ jika sekarang berada di petak $p$ dan masih punya sisa skill $s$?". Jawaban dari satu posisi hanya bergantung pada dua hal itu, bukan pada jalan yang sudah ditempuh. Coba tulis rekursinya, lalu perhatikan apakah ada state yang dihitung berulang kali.
</details>

<details>
<summary>Hint 2: Edge case</summary>

Perhatikan kasus-kasus berikut:

- Rekursi biasa akan TLE karena state yang sama dihitung berulang (eksponensial).
- Petak $0$ atau $N$ berisi jebakan: jawabannya langsung $0$.
- $X = 0$: baris kedua tidak ada di input.
- Posisi jebakan bisa muncul lebih dari sekali.
- $C$ bisa sampai $1000$ padahal skill hanya bisa dipakai paling banyak $\lfloor N/K \rfloor$ kali.
- $N$ sampai $1000$, sehingga kedalaman rekursi bisa mendekati batas rekursi bawaan Python.
- Hasil harus dimodulo $10^9+7$.
</details>

<details>
<summary>Hint 3: Cara melewati edge case</summary>

1. Baca seluruh input dengan `sys.stdin.read().split()`, ambil `N K C X`, lalu `X` angka berikutnya sebagai jebakan (kalau `X = 0`, tidak ada yang diambil).
2. Simpan jebakan dalam `set` agar pengecekan $O(1)$ dan duplikat tidak masalah.
3. Buat fungsi rekursif `go(pos, sisa)`: kembalikan `0` jika `pos > N` atau `pos` jebakan, `1` jika `pos == N`; selain itu jumlahkan `go(pos+1, sisa)`, `go(pos+2, sisa)`, dan (jika `sisa > 0`) `go(pos+K, sisa-1)`.
4. Simpan hasil tiap `(pos, sisa)` dalam `dict` (memoisasi). Tanpa library tambahan.
5. Jadikan `C = min(C, N // K)` agar jumlah state kecil.
6. Naikkan batas rekursi dengan `sys.setrecursionlimit(10000)`.
7. Panggil `go(0, C)` dan cetak hasilnya (sudah `% MOD`). Jika $0$ jebakan, `go` otomatis mengembalikan $0$.
</details>

## Logika Soal

Labubu mulai di petak $0$ dan harus tiba tepat di petak $N$. Tiap langkah ada 3 pilihan: $+1$, $+2$, atau $+K$ (skill, maksimal $C$ kali). Tidak boleh mendarat di jebakan, dan tidak boleh melewati $N$. Yang dihitung adalah banyaknya urutan langkah berbeda, dimodulo $10^9+7$.

Definisikan $f(p, s)$ sebagai banyaknya cara mencapai $N$ dari petak $p$ dengan sisa skill $s$:

$$
f(p, s) =
\begin{cases}
0 & p > N \text{ atau } p \text{ jebakan} \\
1 & p = N \\
f(p+1, s) + f(p+2, s) + [s>0]\, f(p+K, s-1) & \text{lainnya}
\end{cases}
$$

Jawabannya adalah $f(0, C)$. Perhatikan bahwa jika $0$ jebakan, $f(0, C) = 0$; jika $N$ jebakan, cabang $p = N$ juga bernilai $0$ karena dicek lebih dulu sebelum aturan $p = N$. Keduanya sesuai dengan aturan soal.

Tanpa memoisasi, rekursi ini bercabang 2 sampai 3 dan membutuhkan waktu eksponensial (mirip Fibonacci). Dengan memoisasi, setiap state $(p, s)$ dihitung sekali sehingga kompleksitasnya $O(N \cdot \min(C, N/K))$. Karena $K \ge 3$, nilai efektif $C \le 333$, jadi paling banyak sekitar $3 \times 10^5$ state.

## Logika Kode

Kode lengkap ada di [sol.py](sol.py). Fungsi yang tersedia:

| Fungsi | Peran |
|---|---|
| `brute` | Rekursi biasa tanpa memo, hanya untuk verifikasi input kecil |
| `dp_memo` | DP top-down dengan memoisasi memakai `dict` (dipakai di `main`) |
| `dp_tabular` | DP bottom-up `dp[pos][terpakai]` sebagai pembanding |
| `parse` | Mengubah daftar bilangan menjadi `n, k, c, trap` |
| `main` | Membaca input, memanggil `dp_memo`, mencetak hasil |

Alur `dp_memo`:

1. `c = min(c, n // k)`: skill tidak mungkin dipakai lebih dari $\lfloor N/K \rfloor$ kali.
2. `memo = {}` menyimpan hasil `(pos, sisa)`.
3. `go(pos, sisa)` memeriksa basis (`pos > n` atau jebakan → 0, `pos == n` → 1). Jika `(pos, sisa)` sudah ada di `memo`, langsung dikembalikan. Kalau belum, hitung tiga cabang, modulo, simpan, lalu kembalikan.
4. Pemanggilan awal `go(0, c)`.

Alur `main`:

1. `sys.setrecursionlimit(10000)` karena kedalaman rekursi bisa sampai sekitar $N$.
2. Seluruh input dibaca sekaligus dengan `sys.stdin.read().split()`, sehingga kasus `X = 0` (tanpa baris kedua) tertangani otomatis. `parse` mengambil `X` angka setelah `N K C X` sebagai jebakan dan mengubahnya menjadi `frozenset`.
3. Cetak `dp_memo(n, k, c, trap)`.

Library yang dipakai hanya `sys`.

