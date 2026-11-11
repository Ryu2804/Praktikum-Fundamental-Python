import sys
from array import array
from itertools import accumulate

# Nilai alfabet: a/A = 1, b/B = 2, ..., z/Z = 26.
_TABLE = bytearray(range(256))
for _i in range(26):
    _TABLE[ord("a") + _i] = _i + 1
    _TABLE[ord("A") + _i] = _i + 1
_TABLE = bytes(_TABLE)


def _generate(s: bytes) -> bytes:
    """Bentuk password dari string s (tanpa spasi) secara iteratif."""
    n = len(s)
    if n <= 1:
        return s

    # pref[i] = total nilai alfabet dari s[0:i]
    pref = array("i", [0])
    pref.extend(accumulate(s.translate(_TABLE)))

    out = bytearray()
    # Tugas pada stack: (mode, kiri, kanan, terbalik)
    # mode 0 = proses, mode 1 = langsung tulis ke output.
    stack = [(0, 0, n, False)]

    while stack:
        mode, left, right, reversed_flag = stack.pop()
        length = right - left
        if length == 0:
            continue

        if mode == 1:
            seg = s[left:right]
            out.extend(seg[::-1] if reversed_flag else seg)
            continue

        if length == 1:
            out.append(s[left])
            continue

        # Bagian yang seluruh karakternya sama tidak berubah jika dibalik.
        if length >= 64:
            seg = s[left:right]
            if seg.count(seg[0]) == length:
                out.extend(seg[::-1] if reversed_flag else seg)
                continue

        mid = (left + right) // 2

        if not reversed_flag:
            # String logis saat ini adalah s[left:right].
            sum_left = pref[mid] - pref[left]
            sum_right = pref[right] - pref[mid]
            left_task = (0, left, mid, False)
            right_task = (0, mid, right, False)
            left_reversed = (1, left, mid, True)
            right_reversed = (1, mid, right, True)
        else:
            # reverse(s[left:right]) = reverse(s[right-mid:right])
            #                          + reverse(s[left:right-mid])
            sum_left = pref[right] - pref[right - mid]
            sum_right = pref[right - mid] - pref[left]
            left_task = (0, right - mid, right, True)
            right_task = (0, left, right - mid, True)
            left_reversed = (1, right - mid, right, False)
            right_reversed = (1, left, right - mid, False)

        if sum_left < sum_right:
            # enkripsi(kiri) + reverse(kanan)
            stack.append(right_reversed)
            stack.append(left_task)
        elif sum_left > sum_right:
            # reverse(kiri) + enkripsi(kanan)
            stack.append(right_task)
            stack.append(left_reversed)
        else:
            # enkripsi(kiri) + enkripsi(kanan)
            stack.append(right_task)
            stack.append(left_task)

    return bytes(out)


def recurse_wording():
    data = sys.stdin.buffer.read()
    # Soal meminta seluruh spasi dihilangkan.
    s = data.translate(None, b" \t\r\n")
    sys.stdout.buffer.write(_generate(s) + b"\n")


if __name__ == "__main__":
    recurse_wording()
