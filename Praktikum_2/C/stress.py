from __future__ import annotations

import random
import subprocess


def gen():
    N = random.randint(1, 8)
    vocab = [f"w{i}" for i in range(random.randint(1, 5))]

    docs = []
    for _ in range(N):
        if random.random() < 0.2:
            docs.append("")
        else:
            L = random.randint(1, 8)
            docs.append(" ".join(random.choice(vocab) for _ in range(L)))

    if random.random() < 0.15:
        q = ""
    else:
        L = random.randint(1, 6)
        q = " ".join(random.choice(vocab) for _ in range(L))

    M = len(q.split())
    return "\n".join([f"{N} {M}"] + docs + [q]) + "\n"


for t in range(1000):
    inp = gen()
    a = subprocess.run(["python3", "sol.py"], input=inp, capture_output=True, text=True)
    b = subprocess.run(["python3", "brute.py"], input=inp, capture_output=True, text=True)
    if a.stdout.strip() != b.stdout.strip():
        print("MISMATCH on test", t)
        print("--- input ---")
        print(inp)
        print("--- sol stdout ---")
        print(a.stdout)
        print("--- sol stderr ---")
        print(a.stderr)
        print("--- brute stdout ---")
        print(b.stdout)
        print("--- brute stderr ---")
        print(b.stderr)
        break
else:
    print("All 1000 random tests passed.")