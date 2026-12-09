# 채점용 테스트 파일입니다. 이 파일은 고치지 마세요!
import pytest

from solution09 import is_palindrome, compress


# 1. is_palindrome
@pytest.mark.parametrize(
    "s, expected",
    [
        ("level", True),
        ("Never odd or even", True),
        ("hello", False),
        ("a", True),
        ("", True),
        ("ab", False),
        ("A man a plan a canal Panama", True),
    ],
)
def test_01_is_palindrome(s, expected):
    assert is_palindrome(s) == expected


# 2. compress
@pytest.mark.parametrize(
    "s, expected",
    [
        ("aaabcc", "a3b1c2"),
        ("abc", "a1b1c1"),
        ("aabaa", "a2b1a2"),
        ("zzzzzzzzzzzz", "z12"),
        ("", ""),
        ("a", "a1"),
    ],
)
def test_02_compress(s, expected):
    assert compress(s) == expected
