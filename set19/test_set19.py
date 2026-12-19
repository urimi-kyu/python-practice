# 채점용 테스트 파일입니다. 이 파일은 고치지 마세요!
import pytest

from solution19 import is_anagram, total_by_name


# 1. is_anagram
@pytest.mark.parametrize(
    "a, b, expected",
    [
        ("listen", "silent", True),
        ("abc", "abd", False),
        ("aab", "abb", False),
        ("abc", "abcd", False),
        ("Ab", "ab", False),
        ("a", "a", True),
        ("", "", True),
    ],
)
def test_01_is_anagram(a, b, expected):
    assert is_anagram(a, b) == expected


# 2. total_by_name
@pytest.mark.parametrize(
    "records, expected",
    [
        ([("kim", 100), ("lee", 50), ("kim", 30)], {"kim": 130, "lee": 50}),
        ([("a", 5)], {"a": 5}),
        ([("a", 1), ("a", 2), ("a", 3)], {"a": 6}),
        ([("a", 10), ("a", -10)], {"a": 0}),
        ([("x", 1), ("y", 2), ("z", 3)], {"x": 1, "y": 2, "z": 3}),
        ([], {}),
    ],
)
def test_02_total_by_name(records, expected):
    assert total_by_name(records) == expected
