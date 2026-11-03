n, m = map(int, input().split())
mp = [list(map(int, input().split())) for _ in range(n)]
x, y = map(int, input().split())
x -= 1
y -= 1

sisa_pemukiman = sum(row.count(1) for row in mp)
sisa_hutan = sum(row.count(0) for row in mp)
total_pemukiman = sisa_pemukiman

vis = [[False] * m for _ in range(n)]
vis[x][y] = True
q = [(x, y)]

# BFS
while q:
    r, c = q.pop(0)
    if mp[r][c] == 1:
        sisa_pemukiman -= 1
    elif mp[r][c] == 0:
        sisa_hutan -= 1

    for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        nr, nc = r + dr, c + dc
        if 0 <= nr < n and 0 <= nc < m and not vis[nr][nc] and mp[nr][nc] != 2:
            vis[nr][nc] = True
            q.append((nr, nc))

for i in range(n):
    for j in range(m):
        if vis[i][j]:
            print(1, end=' ')
        else:
            print(0, end=' ')
    print()

if total_pemukiman > 0 and sisa_pemukiman == 0:
    print("Pray for Indonesia")
elif sisa_pemukiman < total_pemukiman:
    print("Masa harus tunggu viral dulu?")
elif sisa_hutan == 0:
    print("Semoga tidak ditanami sawit")
else:
    print("Kata bapak, situasi masih terkendali")

