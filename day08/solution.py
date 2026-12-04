# Day 08 모범 답안 (다 풀고 나서 확인하세요)


def min_max(nums):
    return min(nums), max(nums)


def word_count(sentence):
    counts = {}
    for w in sentence.lower().split():
        counts[w] = counts.get(w, 0) + 1
    return counts


def common_items(a, b):
    return sorted(set(a) & set(b))


def group_by_length(words):
    groups = {}
    for w in words:
        n = len(w)
        if n not in groups:
            groups[n] = []
        groups[n].append(w)
    return groups
