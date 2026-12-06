# 6세트 모범 답안 (다 풀고 나서 확인하세요)


def count_pairs(nums, target):
    count = 0
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                count += 1
    return count


def clap_count(n):
    count = 0
    for num in range(1, n + 1):
        for ch in str(num):
            if ch in "369":
                count += 1
    return count
