# 12세트 모범 답안 (다 풀고 나서 확인하세요)


def closest_to_zero(nums):
    best = nums[0]
    for x in nums:
        if abs(x) < abs(best):
            best = x
        elif abs(x) == abs(best) and x > best:
            best = x
    return best


def rank_students(students):
    ordered = sorted(students, key=lambda s: (-s[1], s[0]))
    names = []
    for s in ordered:
        names.append(s[0])
    return names
