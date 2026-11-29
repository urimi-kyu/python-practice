# 10세트 모범 답안 (다 풀고 나서 확인하세요)
from itertools import combinations


def count_substring(s, sub):
    count = 0
    for i in range(len(s) - len(sub) + 1):
        if s.startswith(sub, i):
            count += 1
    return count


def longest_common_prefix(words):
    if not words:
        return ""
    first = words[0]
    for i, ch in enumerate(first):
        for w in words[1:]:
            if i >= len(w) or w[i] != ch:
                return first[:i]
    return first


def count_triangles(sticks):
    count = 0
    for combo in combinations(sticks, 3):
        a, b, c = sorted(combo)
        if a + b > c:
            count += 1
    return count


def min_compressed_length(s):
    best = len(s)
    for k in range(1, len(s) + 1):
        pieces = [s[i:i + k] for i in range(0, len(s), k)]
        result = ""
        prev = pieces[0]
        run = 1
        for p in pieces[1:]:
            if p == prev:
                run += 1
            else:
                result += (str(run) if run > 1 else "") + prev
                prev = p
                run = 1
        result += (str(run) if run > 1 else "") + prev
        best = min(best, len(result))
    return best


def count_queens(n):
    cols, diag1, diag2 = set(), set(), set()

    def place(row):
        if row == n:
            return 1
        total = 0
        for c in range(n):
            if c in cols or (row - c) in diag1 or (row + c) in diag2:
                continue
            cols.add(c)
            diag1.add(row - c)
            diag2.add(row + c)
            total += place(row + 1)
            cols.remove(c)
            diag1.remove(row - c)
            diag2.remove(row + c)
        return total

    return place(0)
