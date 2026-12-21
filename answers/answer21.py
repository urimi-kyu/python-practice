# 21세트 모범 답안 (다 풀고 나서 확인하세요)


def sort_desc(line):
    nums = []
    for p in line.split():
        nums.append(int(p))
    nums = sorted(nums, reverse=True)
    result = []
    for n in nums:
        result.append(str(n))
    return " ".join(result)


def youngest_first(lines):
    ordered = sorted(lines, key=lambda line: int(line.split()[1]))
    names = []
    for line in ordered:
        names.append(line.split()[0])
    return names
