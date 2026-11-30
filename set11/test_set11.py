# 채점용 테스트 파일입니다. 이 파일은 고치지 마세요!
import pytest

from solution11 import (
    can_finish,
    common_elements,
    is_isomorphic,
    longest_consecutive,
    top_k_frequent,
)


# 1. common_elements
@pytest.mark.parametrize(
    "a, b, expected",
    [
        ([1, 2, 2, 3], [2, 2, 3, 4], [2, 3]),
        ([5, 1, 9], [9, 5, 7], [5, 9]),
        ([1, 2], [3, 4], []),
        ([], [1, 2], []),
        ([], [], []),
        ([-1, 0, 1], [1, 0, -2], [0, 1]),
        ([7, 7, 7], [7], [7]),
    ],
)
def test_01_common_elements(a, b, expected):
    assert common_elements(a, b) == expected


# 2. is_isomorphic
@pytest.mark.parametrize(
    "s, t, expected",
    [
        ("egg", "add", True),
        ("foo", "bar", False),
        ("paper", "title", True),
        ("ab", "aa", False),
        ("aa", "ab", False),
        ("", "", True),
        ("a", "z", True),
        ("badc", "baba", False),
    ],
)
def test_02_is_isomorphic(s, t, expected):
    assert is_isomorphic(s, t) is expected


# 3. longest_consecutive
_BIG = list(range(1, 100001))
_BIG = _BIG[::2] + _BIG[1::2]  # 순서를 뒤섞은 1~100000


@pytest.mark.parametrize(
    "nums, expected",
    [
        ([100, 4, 200, 1, 3, 2], 4),
        ([0, 3, 7, 2, 5, 8, 4, 6, 0, 1], 9),
        ([1, 2, 2, 3], 3),
        ([5], 1),
        ([], 0),
        ([-2, -1, 0, 10], 3),
        ([10, 30, 20], 1),
        (_BIG, 100000),
    ],
)
def test_03_longest_consecutive(nums, expected):
    assert longest_consecutive(nums) == expected


# 4. top_k_frequent
@pytest.mark.parametrize(
    "words, k, expected",
    [
        (["i", "love", "leet", "i", "love", "code"], 2, ["i", "love"]),
        (["a", "b", "a", "c", "c", "c"], 1, ["c"]),
        (["b", "a", "b", "a", "c"], 2, ["a", "b"]),
        (["x"], 3, ["x"]),
        ([], 2, []),
        (["b", "a", "c"], 3, ["a", "b", "c"]),
        (["the", "day", "is", "sunny", "the", "the", "the", "sunny", "is", "is"], 4,
         ["the", "is", "sunny", "day"]),
    ],
)
def test_04_top_k_frequent(words, k, expected):
    assert top_k_frequent(words, k) == expected


# 5. can_finish
@pytest.mark.parametrize(
    "num_courses, prerequisites, expected",
    [
        (2, [[1, 0]], True),
        (2, [[1, 0], [0, 1]], False),
        (4, [[1, 0], [2, 1], [3, 2]], True),
        (3, [[0, 1], [1, 2], [2, 0]], False),
        (1, [], True),
        (1, [[0, 0]], False),
        (5, [[1, 0], [2, 0], [3, 1], [3, 2], [4, 3]], True),
        (4, [[1, 0], [2, 1], [1, 2], [3, 0]], False),
        (3, [], True),
    ],
)
def test_05_can_finish(num_courses, prerequisites, expected):
    assert can_finish(num_courses, prerequisites) is expected
