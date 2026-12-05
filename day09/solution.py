# Day 09 모범 답안 (다 풀고 나서 확인하세요)


def greet(name, greeting="안녕하세요"):
    return f"{greeting}, {name}님!"


def most_frequent(nums):
    counts = {}
    for n in nums:
        counts[n] = counts.get(n, 0) + 1
    best = max(counts.values())
    candidates = [n for n, c in counts.items() if c == best]
    return min(candidates)


def describe(nums):
    if not nums:
        return 0, 0, 0.0
    total = sum(nums)
    return len(nums), total, round(total / len(nums), 2)


def clamp_all(nums, low=0, high=100):
    result = []
    for x in nums:
        if x < low:
            x = low
        elif x > high:
            x = high
        result.append(x)
    return result
