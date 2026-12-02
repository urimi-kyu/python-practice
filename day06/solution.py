# Day 06 모범 답안 (다 풀고 나서 확인하세요)


def count_over(nums, limit):
    count = 0
    for n in nums:
        if n > limit:
            count += 1
    return count


def merge_sorted(a, b):
    return sorted(a + b)


def row_sums(grid):
    result = []
    for row in grid:
        result.append(sum(row))
    return result


def top_two(nums):
    unique = []
    for n in nums:
        if n not in unique:
            unique.append(n)
    unique = sorted(unique, reverse=True)
    result = []
    for n in unique:
        if len(result) < 2:
            result.append(n)
    return result
