# 18세트 모범 답안 (다 풀고 나서 확인하세요)


def count_above_average(nums):
    if len(nums) == 0:
        return 0
    avg = sum(nums) / len(nums)
    count = 0
    for x in nums:
        if x > avg:
            count += 1
    return count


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
        if current > best:
            best = current
    return best
