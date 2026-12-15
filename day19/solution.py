# Day 19 모범 답안 (다 풀고 나서 확인하세요)


def square_all(nums):
    return list(map(lambda x: x ** 2, nums))


def keep_long(words, n):
    return list(filter(lambda w: len(w) >= n, words))


def make_scoreboard(names, scores):
    return dict(zip(names, scores))


def rank_names(names, scores):
    pairs = list(zip(names, scores))
    ordered = sorted(pairs, key=lambda p: (-p[1], p[0]))
    return [name for name, score in ordered]
