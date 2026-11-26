n = int(input())
rute = []

for i in range(1, n + 1):
    perintah = input().split()
    x = 0
    y = 0
    total = 0
    for p in perintah:
        langkah = int(p[:-1])
        arah = p[-1]
        total += langkah
        if arah == "U":
            y += langkah
        elif arah == "D":
            y -= langkah
        elif arah == "R":
            x += langkah
        elif arah == "L":
            x -= langkah
    jarak = (x * x + y * y) ** 0.5
    rute.append([total, jarak, i])

target = int(input())
rute.sort()

for i in range(len(rute)):
    if rute[i][2] == target:
        print(i + 1)
        break
