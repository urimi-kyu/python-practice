# 채점용 테스트 파일입니다. 이 파일은 고치지 마세요!
import pytest

from solution17 import capitalize_words, caesar


# 1. capitalize_words
@pytest.mark.parametrize(
    "s, expected",
    [
        ("hello world", "Hello World"),
        ("i love python", "I Love Python"),
        ("python", "Python"),
        ("a b c", "A B C"),
        ("a", "A"),
        ("", ""),
    ],
)
def test_01_capitalize_words(s, expected):
    assert capitalize_words(s) == expected


# 2. caesar
@pytest.mark.parametrize(
    "s, k, expected",
    [
        ("abc", 1, "bcd"),
        ("xyz", 3, "abc"),
        ("hello world", 5, "mjqqt btwqi"),
        ("a b", 0, "a b"),
        ("az", 26, "az"),
        ("zebra", 100, "vaxnw"),
        ("", 7, ""),
    ],
)
def test_02_caesar(s, k, expected):
    assert caesar(s, k) == expected
