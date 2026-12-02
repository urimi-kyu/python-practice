# 1세트: 2문제
# 문제 설명은 problems.md 를 보세요.
# 각 함수의 `pass`를 지우고 코드를 작성하면 됩니다.


def sum_of_digits(n):
    """1. n의 각 자리 숫자를 모두 더한 값"""
    ans = 0
    key = str(n)
    for i in range(len(key)):
                   ans += int(key[i])
    return ans


def count_vowels(s):
    """2. 소문자 문자열 s에 들어 있는 모음(a, e, i, o, u)의 개수"""
    ans = 0
    s = s.lower()
    for ch in s:
            if ch in "aeiou":
                    ans += 1
    return ans
