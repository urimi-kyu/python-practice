# 채점용 테스트 파일입니다. 이 파일은 고치지 마세요!
import pytest

from solution11 import count_words, first_unique_index


# 1. count_words
@pytest.mark.parametrize(
    "words, expected",
    [
        (["a", "b", "a"], {"a": 2, "b": 1}),
        (["x", "x", "x"], {"x": 3}),
        (["cat", "dog", "cat", "bird"], {"cat": 2, "dog": 1, "bird": 1}),
        (["z"], {"z": 1}),
        ([], {}),
    ],
)
def test_01_count_words(words, expected):
    assert count_words(words) == expected


# 2. first_unique_index
@pytest.mark.parametrize(
    "s, expected",
    [
        ("abca", 1),
        ("aabb", -1),
        ("hello", 0),
        ("aabbc", 4),
        ("", -1),
        ("z", 0),
        ("abcabc", -1),
    ],
)
def test_02_first_unique_index(s, expected):
    assert first_unique_index(s) == expected
