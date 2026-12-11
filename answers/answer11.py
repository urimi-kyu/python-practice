# 11세트 모범 답안 (다 풀고 나서 확인하세요)


def count_words(words):
    count = {}
    for w in words:
        count[w] = count.get(w, 0) + 1
    return count


def first_unique_index(s):
    for i in range(len(s)):
        if s.count(s[i]) == 1:
            return i
    return -1
