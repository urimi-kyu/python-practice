# Day 14 모범 답안 (다 풀고 나서 확인하세요)


def split_even_odd(nums):
    evens = [x for x in nums if x % 2 == 0]
    odds = [x for x in nums if x % 2 != 0]
    return evens, odds


def top_scores(scores, n=3):
    return sorted(scores, reverse=True)[:n]


def group_by_initial(words):
    groups = {}
    for word in sorted(words):
        groups.setdefault(word[0], []).append(word)
    return groups


def popular_tags(items, min_count=2):
    counts = {}
    for item in items:
        for tag in set(item["tags"]):
            counts[tag] = counts.get(tag, 0) + 1
    chosen = [tag for tag in counts if counts[tag] >= min_count]
    return sorted(chosen, key=lambda t: (-counts[t], t))
