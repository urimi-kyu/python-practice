# 채점용 테스트 파일입니다. 이 파일은 고치지 마세요!
import pytest

from solution02 import even_square_sum, second_largest


# 1. even_square_sum
@pytest.mark.parametrize(
    "nums, expected",
    [
        ([1, 2, 3, 4], 20),
        ([1, 3, 5], 0),
        ([-2, 3, 6], 40),
        ([0, 7, 10], 100),
        ([], 0),
        ([8], 64),
        ([-4, -4, 1], 32),
    ],
)
def test_01_even_square_sum(nums, expected):
    assert even_square_sum(nums) == expected


# 2. second_largest
@pytest.mark.parametrize(
    "nums, expected",
    [
        ([3, 1, 2], 2),
        ([5, 5, 3], 3),
        ([10, 9, 10, 8], 9),
        ([-1, -5, -3], -3),
        ([1, 2], 1),
        ([7, 7, 7, 4], 4),
        ([0, -1, 0], -1),
    ],
)
def test_02_second_largest(nums, expected):
    assert second_largest(nums) == expected
