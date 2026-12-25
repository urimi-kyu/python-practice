# 25세트 모범 답안 (다 풀고 나서 확인하세요)
from collections import Counter


def vocab_order(words, m):
    counter = Counter(w for w in words if len(w) >= m)
    return sorted(counter, key=lambda w: (-counter[w], -len(w), w))


def smallest_palindrome(text):
    counts = [0] * 26
    for ch in text.upper():
        if "A" <= ch <= "Z":
            counts[ord(ch) - ord("A")] += 1
    odd = [i for i in range(26) if counts[i] % 2 == 1]
    if len(odd) > 1:
        return "I'M SORRY HANSOO"
    half = "".join(chr(ord("A") + i) * (counts[i] // 2) for i in range(26))
    middle = chr(ord("A") + odd[0]) if odd else ""
    return half + middle + half[::-1]
