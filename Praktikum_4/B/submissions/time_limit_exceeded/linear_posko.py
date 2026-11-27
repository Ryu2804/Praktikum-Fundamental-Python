# Linear search jarak ke SEMUA posko tiap paket: O(K * Q)
k = int(input())
posko = []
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
    p = 0
    for i in range(1, k):
        if abs(posko[i] - x) < abs(posko[p] - x):
            p = i
    if x in alamat:
        hasil.append(str(p + 1) + " " + str(alamat[x]))
    else:
        hasil.append("Ora Ketemu Cak! " + str(p + 1))
print("\n".join(hasil))
