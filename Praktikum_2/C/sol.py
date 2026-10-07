import sys
import math


def tokenize(line: str) -> list[str]:
    return line.split()


def build_tf(words: list[str]) -> dict[str, int]:
    tf: dict[str, int] = {}
    for w in words:
        tf[w] = tf.get(w, 0) + 1
    return tf


def magnitude(tf: dict[str, int]) -> float:
    return math.sqrt(sum(v * v for v in tf.values()))


def dot_product(a: dict[str, int], b: dict[str, int]) -> int:
    if len(a) > len(b):
        a, b = b, a
    total = 0
    for w, c in a.items():
        if w in b:
            total += c * b[w]
    return total


def main():
    data = sys.stdin.read().split("\n")
    N, M = map(int, data[0].split())

    documents = data[1:1 + N]
    query_line = data[1 + N] if 1 + N < len(data) else ""

    tf_q = build_tf(tokenize(query_line))
    norm_q = magnitude(tf_q)

    if norm_q == 0.0:
        print(-1)
        return

    best_index = -1
    best_score = -1.0

    for i, doc in enumerate(documents):
        tf_d = build_tf(tokenize(doc))
        norm_d = magnitude(tf_d)
        if norm_d == 0.0:
            continue

        sim = dot_product(tf_q, tf_d) / (norm_q * norm_d)
        idx = i + 1

        if sim > best_score + 1e-9:
            best_score = sim
            best_index = idx
        elif abs(sim - best_score) <= 1e-9 and (best_index == -1 or idx < best_index):
            best_index = idx

    if best_index == -1:
        print(-1)
        return

    print(f"{best_index} {best_score:.6f}")


main()