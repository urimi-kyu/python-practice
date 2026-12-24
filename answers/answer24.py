# 24세트 모범 답안 (다 풀고 나서 확인하세요)
from functools import cmp_to_key


def compress_coords(nums):
    rank = {v: i for i, v in enumerate(sorted(set(nums)))}
    return [rank[x] for x in nums]


def largest_number(nums):
    strs = [str(n) for n in nums]

    def compare(a, b):
        if a + b > b + a:
            return -1  # a를 앞에
        if a + b < b + a:
            return 1
        return 0

    strs.sort(key=cmp_to_key(compare))
    result = "".join(strs)
    return "0" if result[0] == "0" else result
