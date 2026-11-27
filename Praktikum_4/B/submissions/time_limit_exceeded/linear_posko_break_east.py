# Linear search dari timur, berhenti saat jarak mulai membesar: O(K) per paket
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
    p = k - 1
    while p > 0 and abs(posko[p - 1] - x) <= abs(posko[p] - x):
        p -= 1
    if x in alamat:
        hasil.append(str(p + 1) + " " + str(alamat[x]))
    else:
        hasil.append("Ora Ketemu Cak! " + str(p + 1))
print("\n".join(hasil))
