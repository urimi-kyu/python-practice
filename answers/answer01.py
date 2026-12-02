# 1세트 모범 답안 (다 풀고 나서 확인하세요)


def sum_of_digits(n):
    return sum(int(ch) for ch in str(n))


def count_vowels(s):
    count = 0
    for ch in s:
        if ch in "aeiou":
            count += 1
    return count
