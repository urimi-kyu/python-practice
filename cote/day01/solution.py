# 코테 문법 Day 01 모범 답안
from collections import Counter


def read_ints(line):
    return list(map(int, line.split()))


def sort_points(points):
    return sorted(points, key=lambda p: (p[1], -p[0]))


def shift_letters(s, k):
    result = []
    for ch in s:
        if "a" <= ch <= "z":
            result.append(chr((ord(ch) - ord("a") + k) % 26 + ord("a")))
        elif "A" <= ch <= "Z":
            result.append(chr((ord(ch) - ord("A") + k) % 26 + ord("A")))
        else:
            result.append(ch)
    return "".join(result)


def most_frequent_letter(s):
    cnt = Counter(ch for ch in s.lower() if ch.isalpha())
    if not cnt:
        return ""
    return min(cnt, key=lambda c: (-cnt[c], c))
