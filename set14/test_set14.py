# 채점용 테스트 파일입니다. 이 파일은 고치지 마세요!
import pytest

from solution14 import divisors, count_triples


# 1. divisors
@pytest.mark.parametrize(
    "n, expected",
    [
        (1, [1]),
        (2, [1, 2]),
        (7, [1, 7]),
        (12, [1, 2, 3, 4, 6, 12]),
        (16, [1, 2, 4, 8, 16]),
        (36, [1, 2, 3, 4, 6, 9, 12, 18, 36]),
    ],
)
def test_01_divisors(n, expected):
    assert divisors(n) == expected


# 2. count_triples
@pytest.mark.parametrize(
    "nums, expected",
    [
        ([1, 2, 3, 4, 5], 4),
        ([3, 3, 3], 1),
        ([1, 1, 1, 1], 4),
        ([1, 1, 2, 2], 0),
        ([1, 2], 0),
        ([], 0),
        ([0, 0, 0, 0, 0], 10),
    ],
)
def test_02_count_triples(nums, expected):
    assert count_triples(nums) == expected
