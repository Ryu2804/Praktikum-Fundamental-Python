import sys

def solve():
    # Meningkatkan batas rekursi untuk DFS pada grid besar (N, M <= 1000)
    sys.setrecursionlimit(200000000)
    
    input = sys.stdin.read
    data = input().split()
    
    if not data:
        return
    
    # Membaca ukuran peta N x M
    N = int(data[0])
    M = int(data[1])
    
    idx = 2
    grid = []
    for _ in range(N):
        grid.append([int(x) for x in data[idx:idx + M]])
        idx += M
        
    # Membaca koordinat titik awal api (1-indexed dari deskripsi soal)
    X = int(data[idx]) - 1
    Y = int(data[idx + 1]) - 1
    titik_karhutla = (X, Y)
    
    # Matriks untuk menandai petak terdampak
    terdampak = [[0] * M for _ in range(N)]
    
    # Fungsi DFS Rekursif
    def dfs(r, c):
        terdampak[r][c] = 1
        
        # Arah pergerakan: atas, bawah, kiri, kanan
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            
            # Validasi batas peta dan petak yang belum terbakar
            if 0 <= nr < N and 0 <= nc < M:
                if terdampak[nr][nc] == 0 and grid[nr][nc] != 2:
                    dfs(nr, nc)
    
    # Jalankan DFS dari titik_karhutla jika titik awal bukan sungai
    start_r, start_c = titik_karhutla
    if grid[start_r][start_c] != 2:
        dfs(start_r, start_c)
    
    # Cetak matriks status terdampak
    for row in terdampak:
        print(*(row))
        
    # Menghitung statistik petak hutan dan permukiman
    total_permukiman = 0
    permukiman_terdampak = 0
    
    total_hutan = 0
    hutan_terdampak = 0
    
    for i in range(N):
        for j in range(M):
            if grid[i][j] == 1:
                total_permukiman += 1
                if terdampak[i][j] == 1:
                    permukiman_terdampak += 1
            elif grid[i][j] == 0:
                total_hutan += 1
                if terdampak[i][j] == 1:
                    hutan_terdampak += 1

    # Evaluasi kondisi pesan tambahan secara berurutan
    if total_permukiman > 0 and permukiman_terdampak == total_permukiman:
        print("Pray for Indonesia")
    elif permukiman_terdampak > 0:
        print("Masa harus tunggu viral dulu?")
    elif total_hutan > 0 and hutan_terdampak == total_hutan:
        print("Semoga tidak ditanami sawit")
    else:
        print("Kata bapak, situasi masih terkendali")

if __name__ == '__main__':
    solve()