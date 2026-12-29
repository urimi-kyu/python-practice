# 24세트: 2문제
# 문제 설명은 problems.md 를 보세요.
# 각 함수의 `pass`를 지우고 코드를 작성하면 됩니다.


def compress_coords(nums):
    """1. 각 원소마다 "서로 다른 값 중 그보다 작은 값의 개수"를 구하기 (좌표 압축)
    (예: [2, 4, -10, 4, -9] -> [2, 3, 0, 3, 1])"""
    result = sorted(set(nums))
    val = {}
    for i in result:
        val[i] = result.index(i)
    return [val[k] for k in nums]


def largest_number(nums):
    """2. 수들의 순서를 바꿔 이어 붙여서 만들 수 있는 가장 큰 수를 문자열로 (전부 0이면 "0")
    (예: [3, 30, 34, 5, 9] -> "9534330")"""
    
