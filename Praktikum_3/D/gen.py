"""Generator test case untuk soal "RyZ CP".

Jalankan dari direktori ini:
    python3 gen.py
"""

import os
import random
from array import array
from itertools import accumulate

_TABLE = bytearray(range(256))
for _i in range(26):
    _TABLE[ord("a") + _i] = _i + 1
    _TABLE[ord("A") + _i] = _i + 1
_TABLE = bytes(_TABLE)

SECRET_DIR = os.path.join("test", "data", "secret")


def generate(s: bytes) -> bytes:
    n = len(s)
    if n <= 1:
        return s

    pref = array("i", [0])
    pref.extend(accumulate(s.translate(_TABLE)))

    out = bytearray()
    stack = [(0, 0, n, False)]
    while stack:
        mode, left, right, rev = stack.pop()
        length = right - left
        if length == 0:
            continue
        if mode == 1:
            seg = s[left:right]
            out.extend(seg[::-1] if rev else seg)
            continue
        if length == 1:
            out.append(s[left])
            continue
        if length >= 64:
            seg = s[left:right]
            if seg.count(seg[0]) == length:
                out.extend(seg[::-1] if rev else seg)
                continue

        mid = (left + right) // 2
        if not rev:
            sum_left = pref[mid] - pref[left]
            sum_right = pref[right] - pref[mid]
            left_task = (0, left, mid, False)
            right_task = (0, mid, right, False)
            left_rev = (1, left, mid, True)
            right_rev = (1, mid, right, True)
        else:
            sum_left = pref[right] - pref[right - mid]
            sum_right = pref[right - mid] - pref[left]
            left_task = (0, right - mid, right, True)
            right_task = (0, left, right - mid, True)
            left_rev = (1, right - mid, right, False)
            right_rev = (1, left, right - mid, False)

        if sum_left < sum_right:
            stack.append(right_rev)
            stack.append(left_task)
        elif sum_left > sum_right:
            stack.append(right_task)
            stack.append(left_rev)
        else:
            stack.append(right_task)
            stack.append(left_task)
    return bytes(out)


def brute(s: str) -> str:
    def nilai(c):
        return ord(c.lower()) - ord("a") + 1

    if len(s) == 1:
        return s
    mid = len(s) // 2
    kiri, kanan = s[:mid], s[mid:]
    sk = sum(nilai(c) for c in kiri)
    sn = sum(nilai(c) for c in kanan)
    if sk < sn:
        return brute(kiri) + kanan[::-1]
    if sk > sn:
        return kiri[::-1] + brute(kanan)
    return brute(kiri) + brute(kanan)


def random_letters(rng, n):
    alphabet = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
    return "".join(rng.choice(alphabet) for _ in range(n))


def main():
    rng = random.Random(20261110)

    cases = [
        "a",
        "Z",
        "Mas Abdan",
        "Awok",
        "  A b  C  ",
        "bbB",
        "yYayB",
        "abcdefgh",
        "hgfedcba",
        "abababab",
        "aaaaaa",
        "aaaaa",
        "aAbBcC",
        "TheQuickBrownFoxJumpsOverTheLazyDog",
        random_letters(rng, 100),
        random_letters(rng, 1000),
        random_letters(rng, 100000),
        "a" * 500000,
        "ab" * 262144,
        "z" * 999999,
        random_letters(rng, 500000),
        random_letters(rng, 1000000),
    ]

    os.makedirs(SECRET_DIR, exist_ok=True)
    for name in os.listdir(SECRET_DIR):
        if name.endswith(".in") or name.endswith(".ans"):
            os.remove(os.path.join(SECRET_DIR, name))

    for i, raw in enumerate(cases, 1):
        s = raw.replace(" ", "")
        answer = generate(s.encode()).decode()
        if len(s) <= 5000:
            expected = brute(s)
            assert answer == expected, (i, s, answer, expected)
        with open(os.path.join(SECRET_DIR, f"{i:02d}.in"), "w", encoding="utf-8") as f:
            f.write(raw + "\n")
        with open(os.path.join(SECRET_DIR, f"{i:02d}.ans"), "w", encoding="utf-8") as f:
            f.write(answer + "\n")
        print(f"{i:02d}: len={len(s):>7} -> {answer[:40]}{'...' if len(answer) > 40 else ''}")


if __name__ == "__main__":
    main()
