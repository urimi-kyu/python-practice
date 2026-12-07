# Day 11 모범 답안 (다 풀고 나서 확인하세요)


def squares_of_evens(nums):
    return [n * n for n in nums if n % 2 == 0]


def word_lengths(words):
    return {w: len(w) for w in words}


def reverse_each(words):
    return [w[::-1] for w in words]


def flatten_odds(matrix):
    return [x for row in matrix for x in row if x % 2 == 1]
