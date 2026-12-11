# 10세트: 2문제
# 문제 설명은 problems.md 를 보세요.
# 각 함수의 `pass`를 지우고 코드를 작성하면 됩니다.


def remove_duplicates(nums):
    """1. 처음 나온 순서를 유지하면서 중복을 없앤 새 리스트 (예: [1, 2, 2, 3, 1] -> [1, 2, 3])"""
    result = []
    for i in nums:
        if i not in result:
            result.append(i)
    return result

def rotate_left(nums, k):
    if not nums:              # 빈 리스트는 먼저 처리
        return []
    k = k % len(nums)         # 줄인 값을 k에 다시 담아서 사용
    return nums[k:] + nums[:k]
