# 채점용 테스트 파일입니다. 이 파일은 고치지 마세요!
import pytest

from solution04 import top_k_sum, sort_words


# 1. top_k_sum
@pytest.mark.parametrize(
    "nums, k, expected",
    [
        ([1, 5, 3, 4], 2, 9),
        ([5, 5, 1], 2, 10),
        ([3, 1, 2], 10, 6),
        ([7, 8], 0, 0),
        ([-1, -5, -3], 2, -4),
        ([], 3, 0),
        ([4], 1, 4),
    ],
)
def test_01_top_k_sum(nums, k, expected):
    assert top_k_sum(nums, k) == expected


# 2. sort_words
@pytest.mark.parametrize(
    "words, expected",
    [
        (["banana", "kiwi", "apple", "fig"], ["fig", "kiwi", "apple", "banana"]),
        (["bb", "aa", "c"], ["c", "aa", "bb"]),
        (["b", "a", "b"], ["a", "b", "b"]),
        (["cat", "dog", "ant"], ["ant", "cat", "dog"]),
        ([], []),
        (["abc", "ab", "b", "ba"], ["b", "ab", "ba", "abc"]),
    ],
)
def test_02_sort_words(words, expected):
    assert sort_words(words) == expected
