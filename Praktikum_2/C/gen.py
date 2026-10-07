import os
import random
import subprocess


INPUT_DIR = "testcase/input"
OUTPUT_DIR = "testcase/output"
SOL = "sol.py"


os.makedirs(INPUT_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)


def write_case(num, content):
    idx = f"{num:03d}"
    inp_path = os.path.join(INPUT_DIR, f"input{idx}.txt")
    out_path = os.path.join(OUTPUT_DIR, f"output{idx}.txt")
    with open(inp_path, "w") as f:
        f.write(content)
    result = subprocess.run(
        ["python3", SOL],
        input=content,
        capture_output=True,
        text=True,
    )
    with open(out_path, "w") as f:
        f.write(result.stdout)
    print(f"case {idx}: written ({len(content)} bytes)")


def build(N, docs, query):
    M = len(query.split())
    lines = [f"{N} {M}"] + docs + [query]
    return "\n".join(lines) + "\n"


# ---------- 000-002: samples ----------

write_case(0, build(
    4,
    [
        "the cat sat on the mat",
        "the dog sat",
        "cat dog cat",
        "hello world",
    ],
    "the cat",
))

write_case(1, build(
    2,
    ["cat", "dog"],
    "cat dog",
))

write_case(2, build(
    2,
    ["", "hello"],
    "",
))

# ---------- 003: smallest valid ----------

write_case(3, build(
    1,
    ["apple"],
    "apple",
))

# ---------- 004: perfect match ----------

write_case(4, build(
    3,
    [
        "alpha beta gamma",
        "delta epsilon zeta",
        "alpha beta gamma",
    ],
    "alpha beta gamma",
))

# ---------- 005: no overlap ----------

write_case(5, build(
    3,
    ["one two", "three four", "five six"],
    "seven eight",
))

# ---------- 006: all documents empty ----------

write_case(6, build(
    3,
    ["", "", ""],
    "anything",
))

# ---------- 007: some documents empty ----------

write_case(7, build(
    4,
    ["", "cat sat", "", "dog ran"],
    "cat",
))

# ---------- 008: repeated words, TF > 1 ----------

write_case(8, build(
    3,
    [
        "the the the cat",
        "cat cat",
        "the cat cat cat",
    ],
    "cat cat",
))

# ---------- 009: exact duplicate documents ----------

write_case(9, build(
    3,
    [
        "same same text",
        "same same text",
        "different words",
    ],
    "same text",
))

# ---------- 010: near tie within 1e-9 ----------

# Two docs with identical TF vectors, one has extra noise word
# actually let's just make them mathematically identical sim.
write_case(10, build(
    3,
    [
        "a b",
        "b a",
        "c d",
    ],
    "a b",
))

# ---------- 011: query word appears in one doc only ----------

write_case(11, build(
    4,
    [
        "alpha beta",
        "gamma delta",
        "unique_word here",
        "epsilon zeta",
    ],
    "unique_word",
))

# ---------- 012: long docs, small vocab ----------

random.seed(12)
vocab = ["red", "blue", "green", "yellow"]
docs = []
for _ in range(10):
    words = [random.choice(vocab) for _ in range(500)]
    docs.append(" ".join(words))
query = " ".join(random.choice(vocab) for _ in range(20))
write_case(12, build(len(docs), docs, query))

# ---------- 013: long docs, large vocab, low overlap ----------

random.seed(13)
docs = []
for _ in range(10):
    words = [f"w{random.randint(0, 999)}" for _ in range(500)]
    docs.append(" ".join(words))
query = " ".join(f"w{random.randint(0, 999)}" for _ in range(50))
write_case(13, build(len(docs), docs, query))

# ---------- 014: query words split across multiple docs ----------

write_case(14, build(
    4,
    [
        "alpha beta",
        "gamma delta",
        "alpha gamma",
        "beta delta",
    ],
    "alpha gamma",
))

# ---------- 015: single-character words ----------

write_case(15, build(
    3,
    [
        "a b c d",
        "a a b b",
        "x y z",
    ],
    "a b",
))

# ---------- 016: single very long word (length 20) ----------

long_word = "a" * 20
write_case(16, build(
    2,
    [long_word, "short"],
    long_word,
))

# ---------- 017: all docs identical ----------

write_case(17, build(
    5,
    ["same text here"] * 5,
    "same text",
))

# ---------- 018: N=1000, M=1 ----------

random.seed(18)
docs = []
for _ in range(1000):
    words = [random.choice(["a", "b", "c", "d", "e"]) for _ in range(5)]
    docs.append(" ".join(words))
write_case(18, build(1000, docs, "c"))

# ---------- 019: N=1000, M=2000 worst case ----------

random.seed(19)
vocab = [f"t{i}" for i in range(200)]
docs = []
for _ in range(1000):
    words = [random.choice(vocab) for _ in range(200)]
    docs.append(" ".join(words))
query = " ".join(random.choice(vocab) for _ in range(2000))
write_case(19, build(1000, docs, query))

print("done.")