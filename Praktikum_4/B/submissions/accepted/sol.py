k = int(input())

posko = []
# alamat[posisi_bangunan] = urutan di buku daftar (1-indexed).
# Semua A berbeda dan tiap bangunan pasti terdaftar di posko terdekatnya,
# jadi satu dict untuk semua posko sudah cukup.
alamat = {}
for i in range(k):
    c, m = input().split()
    posko.append(int(c))
    buku = input().split()
    for j in range(len(buku)):
        alamat[int(buku[j])] = j + 1

q = int(input())
hasil = []
for _ in range(q):
    x = int(input())

    # Binary search: cari indeks posko pertama dengan posisi >= x
    kiri = 0
    kanan = k
    while kiri < kanan:
        tengah = (kiri + kanan) // 2
        if posko[tengah] < x:
            kiri = tengah + 1
        else:
            kanan = tengah

    if kiri == k:
        p = k - 1
    elif kiri == 0:
        p = 0
    elif x - posko[kiri - 1] <= posko[kiri] - x:  # seri -> pilih nomor lebih kecil
        p = kiri - 1
    else:
        p = kiri

    if x in alamat:
        hasil.append(str(p + 1) + " " + str(alamat[x]))
    else:
        hasil.append("Ora Ketemu Cak! " + str(p + 1))

print("\n".join(hasil))
