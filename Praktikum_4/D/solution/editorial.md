# Editorial: Jelly Is Back

## Hints

<details>
<summary>Hint 1: Clue awal</summary>

Pergerakan Jelly mengikuti penelusuran **DFS (Depth-First Search) dengan *backtracking*** dan prioritas arah ketat: **Bawah (`D`) → Atas (`U`) → Kiri (`L`) → Kanan (`R`)**. Jelly tidak boleh kembali ke petak yang sudah pernah dilalui pada rute yang sedang ditempuh. Karena jumlah *checkpoint* `"!"` sangat kecil ($1 \le P \le 5$), status *checkpoint* yang sudah diambil dapat disimpan sebagai *bitmask* berukuran $P$ bit.
</details>

<details>
<summary>Hint 2: Edge case</summary>

Perhatikan kasus-kasus berikut:

- Ukuran grid bisa mencapai $1000 \times 1000$, sehingga DFS rekursif biasa dapat menyebabkan `RecursionError` atau *stack overflow* di Python.
- Jelly **tidak boleh melewati petak yang sudah pernah dilalui sebelumnya** pada rute tersebut, bahkan setelah labirin berubah. Jika suatu cabang gagal (buntu), penanda jalur (`on_path`) harus dibatalkan saat *backtrack* agar cabang lain tetap dapat menggunakan petak tersebut.
- Sel *checkpoint* `"!"` selalu dapat dilalui baik sebelum maupun sesudah labirin berubah.
- Jelly belum boleh keluar meski melewati petak $(N-1, M-1)$ apabila belum seluruh $P$ *checkpoint* diambil.
</details>

<details>
<summary>Hint 3: Cara melewati edge case</summary>

1. Beri indeks $0$ sampai $P-1$ untuk setiap petak `"!"`. Status penelusuran direpresentasikan oleh `(pos, mask)`.
2. Paritas perubahan labirin dicek dari jumlah bit `1` pada `mask`:
   - Genap (`parity == 0`): `.` dan `!` bisa dilalui, `#` adalah tembok.
   - Ganjil (`parity == 1`): `#` dan `!` bisa dilalui, `.` adalah tembok.
3. Simpan dua penanda:
   - `on_path[pos]`: bernilai `1` jika petak `pos` sedang berada di rute aktif (di-reset menjadi `0` saat *backtrack*), untuk melarang melewati petak yang sama dua kali.
   - `visited[mask][pos]`: penanda status `(pos, mask)` yang sudah pernah dijelajahi agar kompleksitas tetap $O(2^P \cdot N \cdot M)$.
4. Gunakan **DFS iteratif** memakai *explicit stack* dan coba arah berurutan `D`, `U`, `L`, `R`. Begitu mencapai `(N-1, M-1)` dengan `mask == (1 << P) - 1`, cetak jalur yang terbentuk; jika *stack* kosong, cetak `"Jelly meninggal kelaparan"`.
</details>

## Logika Soal

Kita memodelkan labirin sebagai graf berstatus $(pos, \text{mask})$, dengan:
- $pos = r \cdot M + c$ adalah posisi Jelly saat ini ($0 \le r < N$, $0 \le c < M$),
- $\text{mask} \in [0, 2^P - 1]$ adalah *bitmask* himpunan *checkpoint* `"!"` yang sudah diambil.

Setiap kali Jelly melangkah ke petak `"!"` ke-$k$ yang belum diambil, $\text{mask}$ berubah menjadi $\text{mask} \mid 2^k$ dan paritas labirin berbalik (`parity ^= 1`). Karena Jelly tidak boleh melewati petak yang sudah dilalui sebelumnya, penanda `on_path[pos]` selalu diperiksa sebelum melangkah dan di-reset menjadi `0` ketika cabang gagal (*backtrack*).

Pada Contoh 1 dengan prioritas `D > U > L > R`:
- Jika dari $(1, 1)$ Jelly turun ke bawah menuju $(3, 4)$ terlebih dahulu lalu naik ke $(1, 4)$ pada labirin terbalik, Jelly akan terjebak di $(1, 4)$ karena $(1, 1)$ sudah pernah dilalui.
- DFS melakukan *backtrack* ke $(1, 1)$ lalu mengambil arah kanan (`R`) menuju $(1, 4)$ (`RDRRR`), kemudian pada labirin terbalik langsung turun (`DD`) menuju $(3, 4)$, dan pada labirin asli kembali turun lalu ke kanan (`DR`) menuju pintu keluar $(4, 5)$, menghasilkan rute **`RDRRRDDDR`**.

Kompleksitas waktu dan ruang terburuk adalah $O(2^P \cdot N \cdot M)$ dengan $P \le 5$ ($2^P \le 32$) dan $N, M \le 1000$. Alokasi `bytearray` per `mask` secara *lazy* menjaga penggunaan memori jauh di bawah batas $256\text{ MB}$.

## Logika Kode

Kode lengkap ada di [sol.py](sol.py):

1. Baca $N, M$, $P$, dan gabungkan grid labirin menjadi satu array byte `flat` berukuran $N \cdot M$, lalu petakan setiap sel `"!"` ke indeks $0 \dots P-1$.
2. Siapkan `on_path = bytearray(N * M)` untuk melacak petak pada rute aktif dan `visited = [None] * (1 << P)` untuk melacak status `(pos, mask)`.
3. Jalankan DFS iteratif dengan prioritas `D`, `U`, `L`, `R`. Saat mundur (*backtrack*), ubah kembali `on_path[popped_pos] = 0`.
4. Begitu mencapai `target = N * M - 1` dengan `nmask == (1 << P) - 1`, cetak `"".join(path)`. Jika tidak ada rute yang berhasil, cetak `"Jelly meninggal kelaparan"`.
