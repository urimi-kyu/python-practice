# Day 20 모범 답안 (다 풀고 나서 확인하세요)


def number_lines(lines):
    return [f"{i}. {line}" for i, line in enumerate(lines, start=1)]


def find_indexes(nums, target):
    return [i for i, v in enumerate(nums) if v == target]


def check_numbers(nums):
    return (all(x > 0 for x in nums), any(x % 2 == 0 for x in nums))


def top_student(names, scores):
    if not names:
        return None
    return max(zip(names, scores), key=lambda p: p[1])[0]
