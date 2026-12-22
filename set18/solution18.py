# 18세트: 2문제
# 문제 설명은 problems.md 를 보세요.
# 각 함수의 `pass`를 지우고 코드를 작성하면 됩니다.

def count_above_average(nums):
    """1. 평균보다 큰 수의 개수 (예: [1, 2, 3, 4, 5] -> 2)"""
    if nums:
        avg = sum(nums) / len(nums)
        answer = 0
        for num in nums:
            if num > avg:
                answer += 1
        return answer
    else:
        return 0
    


def longest_increasing_run(nums):
    if len(nums) == 0:
        return 0
    best = 1
    current = 1
    for i in range(1, len(nums)):
        if nums[i] > nums[i - 1]:
            current += 1
        else:
            current = 1
        if current > best:      # 매번 갱신해야 마지막 구간도 잡혀요
            best = current
    return best

