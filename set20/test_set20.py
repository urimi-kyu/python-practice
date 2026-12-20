# 채점용 테스트 파일입니다. 이 파일은 고치지 마세요!
import pytest

from solution20 import reverse_each_word, longest_word


# 1. reverse_each_word
@pytest.mark.parametrize(
    "s, expected",
    [
        ("hello world", "olleh dlrow"),
        ("a bc def", "a cb fed"),
        ("python", "nohtyp"),
        ("abc abc", "cba cba"),
        ("a", "a"),
        ("", ""),
    ],
)
def test_01_reverse_each_word(s, expected):
    assert reverse_each_word(s) == expected


# 2. longest_word
@pytest.mark.parametrize(
    "sentence, expected",
    [
        ("I love python", "python"),
        ("cat dog bird", "bird"),
        ("abc def ghi", "abc"),
        ("hi hello hey world", "hello"),
        ("one", "one"),
        ("a bb ccc dd", "ccc"),
        ("", ""),
    ],
)
def test_02_longest_word(sentence, expected):
    assert longest_word(sentence) == expected
