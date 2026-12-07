# 6세트: 2문제
# 문제 설명은 problems.md 를 보세요.
# 각 함수의 `pass`를 지우고 코드를 작성하면 됩니다.


def count_pairs(nums, target):
    """1. 서로 다른 두 자리의 합이 target인 쌍의 개수"""
    answer = 0
    for i in range(len(nums)):
        for k in range(i):
            if nums[i] + nums[k] == target:
                answer += 1
    return answer


def clap_count(n):
    """2. 1~n까지 369 게임에서 박수를 치는 총 횟수"""
    answer = 0
    for i in range(1,n+1):
        for ch in str(i):
            if ch in'369':
                answer += 1
    return answer
