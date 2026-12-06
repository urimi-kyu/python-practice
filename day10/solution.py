# Day 10 모범 답안 (다 풀고 나서 확인하세요)


def head_tail(items, n):
    return items[:n], items[-n:]


def is_palindrome(text):
    cleaned = text.lower().replace(" ", "")
    return cleaned == cleaned[::-1]


def chunk(nums, size=2):
    result = []
    for i in range(0, len(nums), size):
        result.append(nums[i:i + size])
    return result


def rotate_left(nums, k):
    if not nums:
        return []
    k %= len(nums)
    return nums[k:] + nums[:k]
