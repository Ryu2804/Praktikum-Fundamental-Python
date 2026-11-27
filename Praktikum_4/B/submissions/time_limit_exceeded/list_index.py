# Binary search posko benar, buku dicari pakai `in` + list.index (linear di C)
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
    if x in buku[p]:
        hasil.append(str(p + 1) + " " + str(buku[p].index(x) + 1))
    else:
        hasil.append("Ora Ketemu Cak! " + str(p + 1))
print("\n".join(hasil))
