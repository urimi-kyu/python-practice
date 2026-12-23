# 23세트 모범 답안 (다 풀고 나서 확인하세요)


def sort_words(words):
    return sorted(set(words), key=lambda w: (len(w), w))


def group_anagrams(words):
    groups = {}
    for w in words:
        key = "".join(sorted(w))
        groups.setdefault(key, []).append(w)
    result = [sorted(g) for g in groups.values()]
    result.sort(key=lambda g: (-len(g), g[0]))
    return result
