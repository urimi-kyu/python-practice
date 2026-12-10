# 10세트 모범 답안 (다 풀고 나서 확인하세요)


def remove_duplicates(nums):
    result = []
    for x in nums:
        if x not in result:
            result.append(x)
    return result


def rotate_left(nums, k):
    if not nums:
        return []
    k = k % len(nums)
    return nums[k:] + nums[:k]
