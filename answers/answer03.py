# 3세트 모범 답안 (다 풀고 나서 확인하세요)


def most_common_char(s):
    count = {}
    for ch in s:
        if ch in count:
            count[ch] += 1
        else:
            count[ch] = 1
    best = ""
    best_cnt = 0
    for ch in sorted(count):
        if count[ch] > best_cnt:
            best = ch
            best_cnt = count[ch]
    return best


def common_count(a, b):
    return len(set(a) & set(b))
