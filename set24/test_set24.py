# 채점용 테스트 파일입니다. 이 파일은 고치지 마세요!
import pytest

from solution24 import compress_coords, largest_number


# 1. compress_coords
@pytest.mark.parametrize(
    "nums, expected",
    [
        ([2, 4, -10, 4, -9], [2, 3, 0, 3, 1]),
        ([1000, 999, 1000, 999, 1000], [1, 0, 1, 0, 1]),
        ([3, 3, 3], [0, 0, 0]),
        ([3, 2, 1], [2, 1, 0]),
        ([-1000000000, 1000000000, 0], [0, 2, 1]),
        ([7], [0]),
        ([], []),
    ],
)
def test_01_compress_coords(nums, expected):
    assert compress_coords(nums) == expected


def test_01_compress_coords_large():
    # 0~49,999 값이 정확히 두 번씩(총 100,000개). 값에 3을 곱하고 -70,000을 해도 순서(등수)는 그대로예요.
    base = [(i * 7919) % 50000 for i in range(100000)]
    nums = [v * 3 - 70000 for v in base]
    assert compress_coords(nums) == base


# 2. largest_number
@pytest.mark.parametrize(
    "nums, expected",
    [
        ([6, 10, 2], "6210"),
        ([3, 30, 34, 5, 9], "9534330"),
        ([12, 121], "12121"),
        ([824, 8247], "8248247"),
        ([10, 2], "210"),
        ([0, 0, 0], "0"),
        ([0], "0"),
        ([1000000000, 999999999, 9], "99999999991000000000"),
    ],
)
def test_02_largest_number(nums, expected):
    assert largest_number(nums) == expected


def test_02_largest_number_large():
    # 9가 30,000개, 12가 30,000개, 1이 30,000개, 0이 10,000개 (총 100,000개). 섞어서 넣어요.
    # 9 → 12 → 1 → 0 순서로 이어 붙이는 게 가장 커요. ("912" > "129", "121" > "112", "10" > "01")
    nums = []
    for _ in range(10000):
        nums += [0, 1, 1, 1, 12, 12, 12, 9, 9, 9]
    nums = nums[::-1]
    assert largest_number(nums) == "9" * 30000 + "12" * 30000 + "1" * 30000 + "0" * 10000
