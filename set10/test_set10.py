# 채점용 테스트 파일입니다. 이 파일은 고치지 마세요!
import pytest

from solution10 import (
    count_queens,
    count_substring,
    count_triangles,
    longest_common_prefix,
    min_compressed_length,
)


# 1. count_substring
@pytest.mark.parametrize(
    "s, sub, expected",
    [
        ("aaaa", "aa", 3),
        ("abababa", "aba", 3),
        ("hello", "l", 2),
        ("abc", "d", 0),
        ("abc", "abcd", 0),
        ("a", "a", 1),
        ("", "a", 0),
    ],
)
def test_01_count_substring(s, sub, expected):
    assert count_substring(s, sub) == expected


# 2. longest_common_prefix
@pytest.mark.parametrize(
    "words, expected",
    [
        (["flower", "flow", "flight"], "fl"),
        (["dog", "racecar", "car"], ""),
        (["alone"], "alone"),
        (["interview", "internet", "interval"], "inter"),
        (["", "abc"], ""),
        ([], ""),
        (["ab", "ab"], "ab"),
        (["abc", "ab", "abcd"], "ab"),
    ],
)
def test_02_longest_common_prefix(words, expected):
    assert longest_common_prefix(words) == expected


# 3. count_triangles
@pytest.mark.parametrize(
    "sticks, expected",
    [
        ([2, 2, 3, 4], 3),
        ([4, 2, 3, 4], 4),
        ([1, 1, 1, 1], 4),
        ([1, 2, 3], 0),
        ([5], 0),
        ([], 0),
        ([3, 4, 5], 1),
        ([1, 1, 10, 10, 10], 7),
        ([3] * 200, 1313400),
    ],
)
def test_03_count_triangles(sticks, expected):
    assert count_triangles(sticks) == expected


# 4. min_compressed_length
@pytest.mark.parametrize(
    "s, expected",
    [
        ("aabbaccc", 7),
        ("ababcdcdababcdcd", 9),
        ("abcabcdede", 8),
        ("abcabcabcabcdededededede", 14),
        ("a", 1),
        ("abcdef", 6),
        ("aaaaaaaaaa", 3),
        ("xababcdcdababcdcd", 17),
    ],
)
def test_04_min_compressed_length(s, expected):
    assert min_compressed_length(s) == expected


# 5. count_queens
@pytest.mark.parametrize(
    "n, expected",
    [
        (1, 1),
        (2, 0),
        (3, 0),
        (4, 2),
        (5, 10),
        (6, 4),
        (8, 92),
    ],
)
def test_05_count_queens(n, expected):
    assert count_queens(n) == expected
