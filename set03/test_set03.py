# 채점용 테스트 파일입니다. 이 파일은 고치지 마세요!
import pytest

from solution03 import most_common_char, common_count


# 1. most_common_char
@pytest.mark.parametrize(
    "s, expected",
    [
        ("banana", "a"),
        ("hello", "l"),
        ("abcabc", "a"),
        ("zzyy", "y"),
        ("q", "q"),
        ("bbaacc", "a"),
        ("xyzzy", "y"),
    ],
)
def test_01_most_common_char(s, expected):
    assert most_common_char(s) == expected


# 2. common_count
@pytest.mark.parametrize(
    "a, b, expected",
    [
        ([1, 2, 3], [3, 4, 5], 1),
        ([1, 2, 2, 3], [2, 2, 3, 3], 2),
        ([1, 2], [3, 4], 0),
        ([], [1, 2], 0),
        ([5, 5, 5], [5], 1),
        ([-1, 0, 1], [1, 0, -1], 3),
    ],
)
def test_02_common_count(a, b, expected):
    assert common_count(a, b) == expected
