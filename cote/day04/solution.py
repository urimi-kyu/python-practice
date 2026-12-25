# 코테 문법 Day 04 모범 답안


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


def alpha_counts(s):
    counts = [0] * 26
    for ch in s:
        if "a" <= ch <= "z":
            counts[ord(ch) - ord("a")] += 1
    return counts


def is_clean_palindrome(s):
    cleaned = "".join(ch for ch in s.lower() if "a" <= ch <= "z" or "0" <= ch <= "9")
    return cleaned == cleaned[::-1]


def rank_letters(s):
    counts = alpha_counts(s)
    pairs = [(chr(i + ord("a")), c) for i, c in enumerate(counts) if c > 0]
    pairs.sort(key=lambda p: (-p[1], p[0]))
    return " ".join(f"{ch}={c}" for ch, c in pairs)
