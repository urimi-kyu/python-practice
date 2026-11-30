# 4세트: 5문제
# 문제 설명은 problems.md 를 보세요.
# 각 함수의 `pass`를 지우고 코드를 작성하면 됩니다.


def sum_even_squares(nums):
    """1. 짝수 제곱의 합"""
    ans = 0
    for i in nums:
        if  i % 2 == 0:
            ans += i ** 2
    return ans


def most_common_char(s):
    """2. 가장 많이 나온 문자 (동률이면 사전순)"""
    ans = {}
    for ch in s:
            if ans[ch] != 0:
                 ans[ch] += 1
            else:
                 ans[ch] = 0
    ans.get()       


def group_anagrams(words):
    """3. 애너그램끼리 묶기"""
    pass


def two_sum(nums, target):
    """4. 합이 target인 두 인덱스"""
    k = len(nums)
    is_target={}
    for i in range(k):
         for j in range(i+1,k,1):
              is_target[nums[i] +nums[j]] = [i,j]
    print(is_target.get(target))

def count_primes(n):
    """5. 1~n 소수의 개수"""
    is_prime = [True] * (n+1)
    is_prime[0] = is_prime[1] = False

    for i in range(2,int(n ** 0.5) +1):
         if is_prime:
              for j in range(i*i,n+1,i):
                   is_prime[j] == False
    return [i for i in range(2,n+1) if is_prime[i]]
