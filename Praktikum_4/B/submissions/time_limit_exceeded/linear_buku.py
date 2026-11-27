# Binary search posko benar, tapi buku daftar dicek satu per satu: O(M) per paket
k = int(input())
posko = []
buku = []
for i in range(k):
    c, m = input().split()
    posko.append(int(c))
    buku.append([int(v) for v in input().split()])
q = int(input())
hasil = []
for _ in range(q):
    x = int(input())
    kiri, kanan = 0, k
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
    elif x - posko[kiri - 1] <= posko[kiri] - x:
        p = kiri - 1
    else:
        p = kiri
    urutan = -1
    for j in range(len(buku[p])):
        if buku[p][j] == x:
            urutan = j + 1
            break
    if urutan != -1:
        hasil.append(str(p + 1) + " " + str(urutan))
    else:
        hasil.append("Ora Ketemu Cak! " + str(p + 1))
print("\n".join(hasil))
