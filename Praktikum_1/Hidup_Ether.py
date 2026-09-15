# Easy
n,m,j = map(int,input().split())
rka = max(1,(n//2))
tc = max(1,(m+n)//2)
mahasiswa = max(1,(j+n+m)%10)
for i in range(rka):
    print("Hidup RKA", end=" ")
print()
for i in range(tc):
    print("Hidup Ether", end=" ")
print()
for i in range(mahasiswa):
    print("Hidup Mahasiswa", end=" ")
print()