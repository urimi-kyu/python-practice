# 11세트 모범 답안 (다 풀고 나서 확인하세요)
from collections import Counter, deque


def common_elements(a, b):
    return sorted(set(a) & set(b))


def is_isomorphic(s, t):
    if len(s) != len(t):
        return False
    s_to_t, t_to_s = {}, {}
    for x, y in zip(s, t):
        if s_to_t.get(x, y) != y or t_to_s.get(y, x) != x:
            return False
        s_to_t[x] = y
        t_to_s[y] = x
    return True


def longest_consecutive(nums):
    values = set(nums)
    best = 0
    for x in values:
        if x - 1 not in values:
            length = 1
            while x + length in values:
                length += 1
            best = max(best, length)
    return best


def top_k_frequent(words, k):
    counter = Counter(words)
    return sorted(counter, key=lambda w: (-counter[w], w))[:k]


def can_finish(num_courses, prerequisites):
    next_courses = {i: [] for i in range(num_courses)}
    in_degree = [0] * num_courses
    for a, b in prerequisites:
        next_courses[b].append(a)
        in_degree[a] += 1
    queue = deque(i for i in range(num_courses) if in_degree[i] == 0)
    taken = 0
    while queue:
        cur = queue.popleft()
        taken += 1
        for nxt in next_courses[cur]:
            in_degree[nxt] -= 1
            if in_degree[nxt] == 0:
                queue.append(nxt)
    return taken == num_courses
