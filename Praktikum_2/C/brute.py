import sys


def main():
    data = sys.stdin.read().split("\n")
    N, M = map(int, data[0].split())
    documents = data[1:1 + N]
    query = data[1 + N] if 1 + N < len(data) else ""

    def tf(words):
        m = {}
        for w in words:
            m[w] = m.get(w, 0) + 1
        return m

    tfq = tf(query.split())
    nq = sum(v * v for v in tfq.values()) ** 0.5

    if nq == 0.0:
        print(-1)
        return

    best_i = -1
    best_s = -1.0

    for i, doc in enumerate(documents):
        tfd = tf(doc.split())
        vocab = set(tfq) | set(tfd)
        dot = sum(tfq.get(w, 0) * tfd.get(w, 0) for w in vocab)
        nd = sum(v * v for v in tfd.values()) ** 0.5
        if nd == 0.0:
            continue

        sim = dot / (nq * nd)
        idx = i + 1
        if sim > best_s + 1e-9:
            best_s = sim
            best_i = idx
        elif abs(sim - best_s) <= 1e-9 and (best_i == -1 or idx < best_i):
            best_i = idx

    if best_i == -1:
        print(-1)
        return
    print(f"{best_i} {best_s:.6f}")


main()