import sys

MOD = 10**9 + 7


def brute(n, k, c, trap):
    """Rekursi biasa tanpa memoisasi (hanya untuk verifikasi input kecil)."""

    def go(pos, sisa):
        if pos > n or pos in trap:
            return 0
        if pos == n:
            return 1
        total = go(pos + 1, sisa) + go(pos + 2, sisa)
        if sisa > 0:
            total += go(pos + k, sisa - 1)
        return total % MOD

    return go(0, c)


def dp_memo(n, k, c, trap):
    """DP top-down (rekursif + memoisasi). State: (posisi, sisa skill)."""
    c = min(c, n // k)

    memo = {}

    def go(pos, sisa):
        if pos > n or pos in trap:
            return 0
        if pos == n:
            return 1
        key = (pos, sisa)
        if key in memo:
            return memo[key]
        total = go(pos + 1, sisa) + go(pos + 2, sisa)
        if sisa > 0:
            total += go(pos + k, sisa - 1)
        memo[key] = total % MOD
        return memo[key]

    return go(0, c)


def dp_tabular(n, k, c, trap):
    """DP bottom-up. dp[pos][u] = banyak cara mencapai pos dengan u skill terpakai."""
    c = min(c, n // k)
    if 0 in trap or n in trap:
        return 0
    dp = [[0] * (c + 1) for _ in range(n + 1)]
    dp[0][0] = 1
    for pos in range(n):
        if pos in trap:
            continue
        for u in range(c + 1):
            v = dp[pos][u]
            if not v:
                continue
            for step, add in ((1, 0), (2, 0), (k, 1)):
                np_, nu = pos + step, u + add
                if np_ <= n and nu <= c and np_ not in trap:
                    dp[np_][nu] = (dp[np_][nu] + v) % MOD
    return sum(dp[n]) % MOD


def parse(data):
    n, k, c, x = data[0], data[1], data[2], data[3]
    trap = frozenset(data[4:4 + x])
    return n, k, c, trap


def main():
    sys.setrecursionlimit(10000)
    data = list(map(int, sys.stdin.read().split()))
    n, k, c, trap = parse(data)
    print(dp_memo(n, k, c, trap))


if __name__ == "__main__":
    main()
