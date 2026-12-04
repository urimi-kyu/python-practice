# 4세트 모범 답안 (다 풀고 나서 확인하세요)


def top_k_sum(nums, k):
    ordered = sorted(nums, reverse=True)
    total = 0
    for x in ordered[:k]:
        total += x
    return total


def sort_words(words):
    return sorted(words, key=lambda w: (len(w), w))
