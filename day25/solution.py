# Day 25 모범 답안


def countdown(n):
    for i in range(n, 0, -1):
        yield i


def fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b


def chunks(items, size):
    for i in range(0, len(items), size):
        yield items[i:i + size]


def long_words_upper(words, n):
    upper = [w.upper() for w in words if len(w) >= n]
    total = sum(len(w) for w in upper)
    return (upper, total)
