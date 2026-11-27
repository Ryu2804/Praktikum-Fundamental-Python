import sys


def solve():
    data = sys.stdin.buffer.read().split()
    if not data:
        return

    n = int(data[0])
    m = int(data[1])
    p = int(data[2])
    flat = b"".join(data[3 : 3 + n])

    nm = n * m
    cp_id = {}
    idx = 0
    for pos, b in enumerate(flat):
        if b == 33:  # ord('!')
            cp_id[pos] = idx
            idx += 1

    full_mask = (1 << p) - 1
    target = nm - 1

    # Prioritas arah: Bawah (D) > Atas (U) > Kiri (L) > Kanan (R)
    # Tidak boleh mengunjungi petak yang sudah pernah dilalui (on_path)
    visited = [None] * (1 << p)
    start_mask = 1 << cp_id[0] if 0 in cp_id else 0

    if target == 0 and start_mask == full_mask:
        sys.stdout.write("\n")
        return

    vis = bytearray(nm)
    vis[0] = 1
    visited[start_mask] = vis

    on_path = bytearray(nm)
    on_path[0] = 1

    # Iterative DFS dengan backtracking untuk on_path
    stack_pos = [0]
    stack_c = [0]
    stack_mask = [start_mask]
    stack_parity = [start_mask.bit_count() & 1]
    stack_dir = [0]
    path = []

    DOT = 46   # ord('.')
    HASH = 35  # ord('#')
    BANG = 33  # ord('!')
    last_row_start = nm - m
    last_col = m - 1

    while stack_pos:
        d = stack_dir[-1]
        if d == 4:
            popped_pos = stack_pos.pop()
            on_path[popped_pos] = 0
            stack_c.pop()
            stack_mask.pop()
            stack_parity.pop()
            stack_dir.pop()
            if path:
                path.pop()
            continue

        stack_dir[-1] = d + 1
        pos = stack_pos[-1]
        c = stack_c[-1]

        if d == 0:  # Down
            if pos >= last_row_start:
                continue
            npos = pos + m
            nc = c
            ch_dir = "D"
        elif d == 1:  # Up
            if pos < m:
                continue
            npos = pos - m
            nc = c
            ch_dir = "U"
        elif d == 2:  # Left
            if c == 0:
                continue
            npos = pos - 1
            nc = c - 1
            ch_dir = "L"
        else:  # Right
            if c == last_col:
                continue
            npos = pos + 1
            nc = c + 1
            ch_dir = "R"

        # Dilarang kembali ke petak yang sudah pernah dilalui pada rute saat ini
        if on_path[npos]:
            continue

        cell = flat[npos]
        parity = stack_parity[-1]
        if cell == BANG:
            mask = stack_mask[-1]
            nmask = mask | (1 << cp_id[npos])
            nparity = parity ^ 1 if nmask != mask else parity
        elif (cell == DOT and parity == 0) or (cell == HASH and parity == 1):
            nmask = stack_mask[-1]
            nparity = parity
        else:
            continue

        nvis = visited[nmask]
        if nvis is None:
            nvis = bytearray(nm)
            visited[nmask] = nvis
        elif nvis[npos]:
            continue
        nvis[npos] = 1
        on_path[npos] = 1

        path.append(ch_dir)
        if npos == target and nmask == full_mask:
            sys.stdout.write("".join(path) + "\n")
            return

        stack_pos.append(npos)
        stack_c.append(nc)
        stack_mask.append(nmask)
        stack_parity.append(nparity)
        stack_dir.append(0)

    sys.stdout.write("Jelly meninggal kelaparan\n")


if __name__ == "__main__":
    solve()
