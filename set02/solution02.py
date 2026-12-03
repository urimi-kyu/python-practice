# 2세트: 2문제
# 문제 설명은 problems.md 를 보세요.
# 각 함수의 `pass`를 지우고 코드를 작성하면 됩니다.


def even_square_sum(nums):
    """1. nums 중 짝수인 값만 제곱해서 모두 더한 값"""
    answer = 0
    for i in nums:
        if i %2 == 0:
            answer += i ** 2
    return answer


def second_largest(nums):
    """2. nums에서 중복을 하나로 보고 두 번째로 큰 값 (서로 다른 값이 2가지 이상 있음)"""
    ex = []
    for i in nums:
        if i not in ex:
            ex.append(i)
    ex = sorted(ex,reverse= True)
    return ex[1]
