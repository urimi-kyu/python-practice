# 3세트: 2문제
# 문제 설명은 problems.md 를 보세요.
# 각 함수의 `pass`를 지우고 코드를 작성하면 됩니다.


def most_common_char(s):
    """1. s에서 가장 많이 나온 문자 (동률이면 사전순으로 가장 앞선 문자)"""
    ex = {}
    for ch in s:
        if ch not in ex:
            ex[ch] =0
        ex[ch] += 1
    keys = sorted(ex)
    answer = max(keys,key = ex.get)
    return answer


def common_count(a, b):
    """2. a와 b에 모두 들어 있는 서로 다른 값의 개수"""
    A = set(a) & set(b)
    answer = len(A)
    return answer
