# 코테 문법 Day 05 모범 답안
from collections import Counter

DIGITS = "0123456789ABCDEF"


def dedupe_keep_order(nums):
    seen = set()
    result = []
    for x in nums:
        if x not in seen:
            seen.add(x)
            result.append(x)
    return result


def sort_by_ones(nums):
    return sorted(nums, key=lambda x: (bin(x).count("1"), x))


def convert_base(s, a, b):
    n = int(s, a)
    if n == 0:
        return "0"
    result = []
    while n > 0:
        n, r = divmod(n, b)
        result.append(DIGITS[r])
    return "".join(reversed(result))


def common_letters(a, b):
    ca = Counter(ch for ch in a if "a" <= ch <= "z")
    cb = Counter(ch for ch in b if "a" <= ch <= "z")
    common = ca & cb
    return "".join(sorted(common.elements()))
