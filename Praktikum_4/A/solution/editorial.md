# Editorial: Urutan Sebelum Kabut

## Hints

<details>
<summary>Hint 1: Clue awal</summary>

Setiap rute hanya perlu dihitung tiga informasinya: **total langkah**, **jarak dari $(0, 0)$**, dan **nomor kertas (indeks input)**. Setelah ketiga nilai tersebut didapat untuk semua $N$ rute, kita tinggal mengurutkan seluruh rute berdasarkan tiga aturan tersebut, lalu mencari posisi rute bernomor $X$.
</details>

<details>
<summary>Hint 2: Edge case</summary>

Perhatikan kasus-kasus berikut:

- Angka langkah pada instruksi bisa lebih dari satu digit (misal `100U`, bukan hanya `4U`), jadi jangan ambil `p[0]` saja.
- Arah `L` dan `D` bisa membuat koordinat $(x, y)$ bernilai negatif, atau kembali ke $(0, 0)$.
- Nomor kertas dan peringkat dimulai dari $1$ (*1-indexed*), bukan $0$.
</details>

<details>
<summary>Hint 3: Cara melewati edge case</summary>

1. Baca tiap baris rute dengan `input().split()`. Untuk setiap token (misal `p = "12U"`), ambil angkanya dengan `int(p[:-1])` dan arahnya dengan `p[-1]`.
2. Simpan setiap rute sebagai list `[total_langkah, jarak, nomor_kertas]`, dengan `jarak = (x * x + y * y) ** 0.5` (atau `x * x + y * y` karena urutan kuadrat jarak sama dengan urutan jarak).
3. Gunakan `rute.sort()` bawaan Python yang otomatis mengurutkan berdasarkan elemen pertama, lalu kedua jika seri, lalu ketiga jika masih seri.
4. Lakukan *linear search* dengan loop `for` biasa pada `rute` yang sudah terurut sampai menemukan `rute[i][2] == target`, lalu cetak `i + 1`.
</details>

## Logika Soal

Diberikan $N$ rute dari titik awal $(0, 0)$. Setiap rute berisi rangkaian instruksi berbentuk `<angka><arah>` dengan arah `U` ($+y$), `D` ($-y$), `R` ($+x$), atau `L` ($-x$).

Untuk setiap rute ke-$i$ ($1 \le i \le N$), kita hitung:
- $\text{total}_i = \sum d$ (jumlah seluruh angka langkah pada rute ke-$i$),
- posisi akhir $(x_i, y_i)$ setelah menjalankan seluruh instruksi,
- jarak Euclidean $\text{jarak}_i = \sqrt{x_i^2 + y_i^2}$ (atau cukup $x_i^2 + y_i^2$).

Seluruh rute diurutkan menaik berdasarkan kunci:
$$(\text{total}_i,\; \text{jarak}_i,\; i)$$

Setelah terurut, kita cukup menelusuri daftar rute secara linear dari indeks `0` hingga `N - 1` untuk menemukan rute yang memiliki nomor kertas $X$, lalu mencetak `indeks + 1`.

Kompleksitas waktu: $O(N \cdot M + N \log N)$ dengan $N \le 100$ dan jumlah instruksi per rute $M \le 50$, sangat cepat sehingga cara penulisan paling sederhana pun pasti lolos batas waktu $1$ detik.

## Logika Kode

Kode lengkap ada di [sol.py](sol.py) tanpa library tambahan apa pun:

1. Baca `n = int(input())` dan siapkan list kosong `rute = []`.
2. Loop `i` dari `1` sampai `n`:
   - Baca instruksi dengan `input().split()`.
   - Hitung `total`, `x`, dan `y` dari tiap token `p` (`langkah = int(p[:-1])`, `arah = p[-1]`).
   - Hitung `jarak = (x * x + y * y) ** 0.5` dan masukkan `[total, jarak, i]` ke `rute`.
3. Baca `target = int(input())` dan panggil `rute.sort()`.
4. Cari `target` secara linear pada `rute`, lalu cetak `i + 1` dan `break`.
