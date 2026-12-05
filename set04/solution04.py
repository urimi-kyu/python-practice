# 4세트: 2문제
# 문제 설명은 problems.md 를 보세요.
# 각 함수의 `pass`를 지우고 코드를 작성하면 됩니다.


def top_k_sum(nums, k):
    """1. nums에서 가장 큰 수부터 k개의 합 (k가 길이보다 크면 전부)"""
    ans = 0
    if k >= len(nums):
        ans += sum(nums)
    else:
        sorted_nums = sorted(nums)
        for i in range(k):
            ans += sorted_nums.pop()
    return ans


def sort_words(words):
    """2. 길이가 짧은 순, 길이가 같으면 사전순으로 정렬한 새 리스트"""
    def sort_key(w):
        return (len(w),w)
    ans = sorted(words,key = sort_key)
    return ans
