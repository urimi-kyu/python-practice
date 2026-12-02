# 채점용 테스트 파일입니다. 이 파일은 고치지 마세요!
import pytest

from solution01 import count_vowels, sum_of_digits


# 1. sum_of_digits
@pytest.mark.parametrize(
    "n, expected",
    [
        (123, 6),
        (9, 9),
        (1000, 1),
        (0, 0),
        (98765, 35),
        (10, 1),
    ],
)
def test_01_sum_of_digits(n, expected):
    assert sum_of_digits(n) == expected


# 2. count_vowels
@pytest.mark.parametrize(
    "s, expected",
    [
        ("hello", 2),
        ("python", 1),
        ("aeiou", 5),
        ("rhythm", 0),
        ("banana", 3),
        ("", 0),
    ],
)
def test_02_count_vowels(s, expected):
    assert count_vowels(s) == expected
