import sys

def solve():
    data = sys.stdin.read().split()
    ipk = float(data[0])
    skill = int(data[1])
    proyek = int(data[2])
    organisasi = int(data[3])
    komunikasi = int(data[4])
    koneksi = int(data[5])

    if koneksi == 1:
        print("9_TO_5")
    elif skill >= 80:
        if proyek >= 3:
            print("9_TO_5")
        else:
            print("SECOND_CHOICE_PERUSAHAAN")
    else:
        if ipk >= 3.5 and komunikasi >= 70:
            if organisasi >= 8 and skill < 40:
                print("PENGANGGURAN")
            else:
                print("SECOND_CHOICE_PERUSAHAAN")
        else:
            print("PENGANGGURAN")

if __name__ == "__main__":
    solve()