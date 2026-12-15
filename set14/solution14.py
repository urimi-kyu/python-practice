# 14세트: 2문제
# 문제 설명은 problems.md 를 보세요.
# 각 함수의 `pass`를 지우고 코드를 작성하면 됩니다.


def divisors(n):
    """1. n의 약수를 작은 것부터 리스트로 (예: 12 -> [1, 2, 3, 4, 6, 12])"""
    answer= []
    for i in range(1,n+1):
        if n % i == 0:
            answer.append(i)
    return answer

def count_triples(nums):
    """2. 서로 다른 세 자리의 합이 3의 배수인 방법의 수 (예: [3, 3, 3] -> 1)"""
    answer = 0
    for first in range(len(nums)):
        for second in range(first+1,len(nums)):
            for third in range(second+1,len(nums)):
                if (nums[first] + nums[second]+ nums[third]) % 3 == 0:
                        answer += 1
    return answer