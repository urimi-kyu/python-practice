# 채점용 테스트 파일입니다. 이 파일은 고치지 마세요!
import pytest

from solution06 import count_pairs, clap_count


# 1. count_pairs
@pytest.mark.parametrize(
    "nums, target, expected",
    [
        ([1, 2, 3, 4], 5, 2),
        ([1, 1, 1], 2, 3),
        ([2, 2, 3, 3], 5, 4),
        ([5], 5, 0),
        ([], 5, 0),
        ([1, 2, 3], 10, 0),
        ([-1, 1, 0, 0], 0, 2),
    ],
)
def test_01_count_pairs(nums, target, expected):
    assert count_pairs(nums, target) == expected


# 2. clap_count
@pytest.mark.parametrize(
    "n, expected",
    [
        (1, 0),
        (2, 0),
        (3, 1),
        (10, 3),
        (13, 4),
        (33, 14),
        (99, 60),
    ],
)
def test_02_clap_count(n, expected):
    assert clap_count(n) == expected
