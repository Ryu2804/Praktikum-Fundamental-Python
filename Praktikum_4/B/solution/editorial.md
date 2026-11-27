# Editorial: Flower in a Hurricane

## Hints

<details>
<summary>Hint 1: Clue awal</summary>

Posisi posko $C_1 < C_2 < \dots < C_K$ sudah **terurut**. Untuk mencari posko terdekat dari $X$, kita tidak perlu mengecek semua $K$ posko: cukup cari posko pertama yang posisinya $\ge X$ dengan **binary search**, lalu bandingkan dengan posko tepat di sebelah kirinya.
</details>

<details>
<summary>Hint 2: Edge case</summary>

Perhatikan kasus-kasus berikut:

- $X$ berada di sebelah barat posko pertama atau di sebelah timur posko terakhir (hanya ada satu kandidat posko).
- $X$ tepat di tengah dua posko (jaraknya sama), maka pilih posko dengan **nomor lebih kecil** (yang di kiri).
- Paket salah alamat tetap harus dilaporkan **nomor posko** tempat paket dititipkan.
- Buku daftar **tidak terurut**, jadi urutan $k$ adalah posisi di buku, bukan peringkat setelah diurutkan.
- Jumlah total bangunan bisa mencapai $10^6$ dan $Q$ mencapai $10^5$. Mengecek buku daftar satu per satu untuk setiap paket bisa memakan $10^5 \times 10^3 = 10^8$ langkah, terlalu lambat.
</details>

<details>
<summary>Hint 3: Cara melewati edge case</summary>

1. Simpan posisi posko di list `posko` (sudah terurut dari input).
2. Saat membaca buku daftar, simpan `alamat[posisi] = urutan` di sebuah dictionary. Karena semua $A_{i,j}$ berbeda dan setiap bangunan pasti terdaftar di posko terdekatnya, satu dictionary untuk semua posko sudah cukup.
3. Untuk setiap paket, binary search indeks `kiri` = posko pertama dengan `posko[kiri] >= x`:
   - `kiri == K` artinya semua posko di barat $X$, jadi pilih posko terakhir.
   - `kiri == 0` artinya semua posko di timur $X$, jadi pilih posko pertama.
   - Selain itu, pilih `kiri - 1` jika `x - posko[kiri - 1] <= posko[kiri] - x` (tanda `<=` menangani kasus seri), jika tidak pilih `kiri`.
4. Jika `x in alamat`, cetak `p alamat[x]`, jika tidak cetak `Ora Ketemu Cak! p`.
</details>

## Logika Soal

Setiap paket membutuhkan dua jawaban: posko terdekat $p$ dan urutan $k$ bangunan $X$ di buku posko $p$.

**Mencari posko.** Karena $C$ terurut menaik, posko terdekat dari $X$ pasti salah satu dari dua posko yang "mengapit" $X$: posko terakhir dengan $C < X$ dan posko pertama dengan $C \ge X$. Indeks posko pertama dengan $C \ge X$ didapat dengan binary search dalam $O(\log K)$. Linear search ke semua posko butuh $O(K)$ per paket, yaitu $10^5 \times 10^5 = 10^{10}$ langkah, jelas tidak lolos.

**Mencari urutan di buku.** Buku tidak terurut, sehingga mencari $X$ satu per satu di buku butuh $O(M_i)$ per paket, hingga $10^8$ langkah total. Solusinya, saat membaca input kita langsung mencatat urutan setiap bangunan di dictionary sehingga pencarian menjadi $O(1)$. (Alternatif lain: urutkan pasangan `(posisi, urutan)` per posko lalu binary search lagi.)

**Kenapa dictionary global aman?** Batasan menjamin setiap bangunan terdaftar di posko terdekatnya dengan aturan seri yang sama dengan CJ. Jadi jika $X$ ada di dictionary, bangunan itu pasti tercatat di posko $p$ yang ditemukan binary search.

Kompleksitas waktu: $O\left(\sum M_i + Q \log K\right)$.

## Logika Kode

Kode lengkap ada di [sol.py](sol.py) tanpa `import` apa pun:

1. Baca `k`, lalu untuk setiap posko baca `c, m` dan buku daftarnya. Simpan `c` ke list `posko` dan `alamat[int(buku[j])] = j + 1`.
2. Baca `q`. Untuk setiap paket `x`:
   - Binary search `kiri`/`kanan` pada `posko` untuk menemukan indeks pertama dengan `posko[tengah] >= x`.
   - Tentukan `p` dengan tiga kasus di Hint 3.
   - Tambahkan `"p k"` atau `"Ora Ketemu Cak! p"` ke list `hasil`.
3. Cetak semua jawaban sekaligus dengan `print("\n".join(hasil))` agar output $10^5$ baris tetap cepat.

## Test Case

Test dibuat oleh [tes.py](../tes.py) (`python3 tes.py --tle` sekaligus memastikan solusi naif di `submissions/time_limit_exceeded/` melewati batas waktu):

| Test | Isi |
|------|-----|
| 01-02 | Contoh soal |
| 03-15 | Edge case: $K = 1$, titik seri, bangunan tepat di posko, koordinat $\pm 10^9$, gap ganjil, posko berurutan, paket di luar jangkauan, paket berulang, buku tidak terurut, $M = 1000$ |
| 16-30 | Acak kecil, dicek silang dengan brute force |
| 31-38 | Acak menengah |
| 39-44, 49 | $K = Q = 10^5$: membunuh linear search posko (penuh, dari barat, dari timur) |
| 45-48 | $M_i = 1000$, paket ke halaman terakhir / salah alamat: membunuh linear search buku |
| 50 | Total $M = 10^6$, membunuh semua varian linear |
