import os
import random

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "test", "data", "secret")
OPS = "+-*"


def num(maxv):
    return random.randint(0, maxv)


def build(n_ops, shape, maxv):
    """Pohon: angka (str) atau (op, kiri, kanan). Dibangun iteratif."""
    if n_ops == 0:
        return str(num(maxv))
    if shape == "left":
        t = str(num(maxv))
        for _ in range(n_ops):
            t = (random.choice(OPS), t, str(num(maxv)))
        return t
    if shape == "right":
        t = str(num(maxv))
        for _ in range(n_ops):
            t = (random.choice(OPS), str(num(maxv)), t)
        return t
    if shape == "balanced":
        l = (n_ops - 1) // 2
        r = n_ops - 1 - l
        return (random.choice(OPS), build(l, shape, maxv), build(r, shape, maxv))
    l = random.randint(0, n_ops - 1)
    return (random.choice(OPS), build(l, shape, maxv), build(n_ops - 1 - l, shape, maxv))


def to_input(t):
    if isinstance(t, str):
        return t
    op, l, r = t
    return "( " + to_input(l) + " " + op + " " + to_input(r) + " )"


def to_answer(t):
    if isinstance(t, str):
        return t
    op, l, r = t
    return "(" + op + " " + to_answer(l) + " " + to_answer(r) + ")"


def write(idx, tree):
    with open(os.path.join(OUT, f"{idx:02d}.in"), "w") as f:
        f.write(to_input(tree) + "\n")
    with open(os.path.join(OUT, f"{idx:02d}.ans"), "w") as f:
        f.write(to_answer(tree) + "\n")


def main():
    random.seed(20261106)
    os.makedirs(OUT, exist_ok=True)
    for fn in os.listdir(OUT):
        os.remove(os.path.join(OUT, fn))

    cases = [
        ("5", ),                                             # sampel 1: satu angka
        ("+", "5", ("*", "3", "2")),                         # sampel 2
        ("-", ("-", "10", "4"), ("+", "7", ("*", "2", "3"))),  # sampel 3
        ("+", "0", "0"),
        ("-", "0", "1000"),
        ("*", "1000", "1000"),
        ("-", ("-", "1", "2"), "3"),                         # kiri: urutan penting
        ("-", "1", ("-", "2", "3")),                         # kanan: urutan penting
    ]
    idx = 1
    for c in cases:
        write(idx, c[0] if len(c) == 1 else c)
        idx += 1

    plan = []
    for n in (2, 3, 4, 5, 6, 8):
        plan.append((n, "random", 9))
    for n in (10, 15, 20, 30, 50):
        plan.append((n, "random", 100))
    for shape in ("left", "right", "balanced"):
        plan.append((10, shape, 1000))
        plan.append((60, shape, 1000))
    for n in (100, 150):
        plan.append((n, "random", 1000))
    plan += [(200, "left", 1000), (200, "right", 1000), (200, "balanced", 1000), (200, "random", 1000)]
    for n, shape, mx in plan:
        write(idx, build(n, shape, mx))
        idx += 1
    print("total", idx - 1)


main()
