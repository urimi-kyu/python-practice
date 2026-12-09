# Day 13 모범 답안 (다 풀고 나서 확인하세요)


def sort_desc(nums):
    return sorted(nums, reverse=True)


def sort_by_length(words):
    return sorted(words, key=len)


def rank_names(students):
    ordered = sorted(students, key=lambda s: (-s["score"], s["name"]))
    return [s["name"] for s in ordered]


def top_words(text, n):
    counts = {}
    for word in text.split():
        counts[word] = counts.get(word, 0) + 1
    return sorted(counts, key=lambda w: (-counts[w], w))[:n]
