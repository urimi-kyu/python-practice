# 2세트 모범 답안 (다 풀고 나서 확인하세요)


def even_square_sum(nums):
    total = 0
    for x in nums:
        if x % 2 == 0:
            total += x * x
    return total


def second_largest(nums):
    return sorted(set(nums))[-2]
