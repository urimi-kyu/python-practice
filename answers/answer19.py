# 19세트 모범 답안 (다 풀고 나서 확인하세요)


def make_count(s):
    count = {}
    for ch in s:
        if ch in count:
            count[ch] += 1
        else:
            count[ch] = 1
    return count


def is_anagram(a, b):
    return make_count(a) == make_count(b)


def total_by_name(records):
    totals = {}
    for name, money in records:
        if name in totals:
            totals[name] += money
        else:
            totals[name] = money
    return totals
