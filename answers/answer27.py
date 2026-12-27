# 27세트 모범 답안 (다 풀고 나서 확인하세요)
from collections import Counter


def statistics(nums):
    n = len(nums)
    mean = round(sum(nums) / n)

    ordered = sorted(nums)
    median = ordered[n // 2]

    cnt = Counter(nums)
    top = max(cnt.values())
    modes = sorted(v for v, c in cnt.items() if c == top)
    mode = modes[1] if len(modes) >= 2 else modes[0]

    return [mean, median, mode, ordered[-1] - ordered[0]]


def top_players(records, m, k):
    times = {}
    best = {}
    for line in records:
        name, score = line.split()
        score = int(score)
        times[name] = times.get(name, 0) + 1
        if name not in best or score > best[name]:
            best[name] = score

    rows = [(name, best[name]) for name in best if times[name] >= m]
    rows.sort(key=lambda p: (p[1], p[0]), reverse=True)
    return ["%s:%d" % (name, score) for name, score in rows[:k]]
