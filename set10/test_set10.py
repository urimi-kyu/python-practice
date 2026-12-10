# 채점용 테스트 파일입니다. 이 파일은 고치지 마세요!
import pytest

from solution10 import remove_duplicates, rotate_left


# 1. remove_duplicates
@pytest.mark.parametrize(
    "nums, expected",
    [
        ([1, 2, 2, 3, 1], [1, 2, 3]),
        ([5, 5, 5], [5]),
        ([4, 3, 2, 1], [4, 3, 2, 1]),
        ([3, 1, 3, 2, 1], [3, 1, 2]),
        ([], []),
        ([7], [7]),
    ],
)
def test_01_remove_duplicates(nums, expected):
    assert remove_duplicates(nums) == expected


# 2. rotate_left
@pytest.mark.parametrize(
    "nums, k, expected",
    [
        ([1, 2, 3, 4, 5], 2, [3, 4, 5, 1, 2]),
        ([1, 2, 3, 4, 5], 0, [1, 2, 3, 4, 5]),
        ([1, 2, 3, 4, 5], 5, [1, 2, 3, 4, 5]),
        ([1, 2, 3, 4, 5], 7, [3, 4, 5, 1, 2]),
        ([], 3, []),
        ([9], 4, [9]),
        ([1, 2], 1, [2, 1]),
    ],
)
def test_02_rotate_left(nums, k, expected):
    assert rotate_left(nums, k) == expected
