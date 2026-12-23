# 코테 문법 Day 02 모범 답안
from collections import Counter


def is_palindrome(s):
    t = s.strip().lower()
    return t == t[::-1]


def count_overlap(s, sub):
    count = 0
    start = 0
    while True:
        pos = s.find(sub, start)
        if pos == -1:
            break
        count += 1
        start = pos + 1
    return count


def rank_students(students):
    return sorted(students, key=lambda x: x[1], reverse=True)


def top_two_letters(s):
    cnt = Counter(ch for ch in s.lower() if "a" <= ch <= "z")
    ranked = sorted(cnt, key=lambda c: (-cnt[c], c))
    return "".join(ranked[:2])
