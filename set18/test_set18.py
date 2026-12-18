# 채점용 테스트 파일입니다. 이 파일은 고치지 마세요!
import pytest

from solution18 import count_above_average, longest_increasing_run


# 1. count_above_average
@pytest.mark.parametrize(
    "nums, expected",
    [
        ([1, 2, 3, 4, 5], 2),
        ([10, 10, 10], 0),
        ([1, 2], 1),
        ([5], 0),
        ([-3, -1, -2, 0], 2),
        ([1, 1, 1, 10], 1),
        ([], 0),
    ],
)
def test_01_count_above_average(nums, expected):
    assert count_above_average(nums) == expected


# 2. longest_increasing_run
@pytest.mark.parametrize(
    "nums, expected",
    [
        ([1, 2, 3, 1, 2], 3),
        ([5, 4, 3, 2, 1], 1),
        ([1, 1, 1], 1),
        ([1, 3, 5, 7], 4),
        ([2, 4, 1, 2, 3, 4, 0], 4),
        ([7], 1),
        ([], 0),
    ],
)
def test_02_longest_increasing_run(nums, expected):
    assert longest_increasing_run(nums) == expected
