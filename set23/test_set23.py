# 채점용 테스트 파일입니다. 이 파일은 고치지 마세요!
import random
from itertools import product

import pytest

from solution23 import sort_words, group_anagrams

LETTERS = "abcdefghijklmnopqrstuvwxyz"


# 1. sort_words
@pytest.mark.parametrize(
    "words, expected",
    [
        (
            ["but", "i", "wont", "hesitate", "no", "more", "no", "more", "it", "cannot", "wait", "im", "yours"],
            ["i", "im", "it", "no", "but", "more", "wait", "wont", "yours", "cannot", "hesitate"],
        ),
        (["b", "a", "b"], ["a", "b"]),
        (["abc", "ab", "b", "ba", "a"], ["a", "b", "ab", "ba", "abc"]),
        (["zz", "a", "zz", "y"], ["a", "y", "zz"]),
        (["x"], ["x"]),
        ([], []),
    ],
)
def test_01_sort_words(words, expected):
    assert sort_words(words) == expected


def test_01_sort_words_large():
    # 길이 1~3인 모든 소문자 단어(18,278개)를 뒤집고 두 번씩 넣어요. (정답은 길이별 사전순 그대로)
    expected = []
    for length in (1, 2, 3):
        expected += ["".join(t) for t in product(LETTERS, repeat=length)]
    words = (expected + expected)[::-1]
    assert sort_words(words) == expected


# 2. group_anagrams
@pytest.mark.parametrize(
    "words, expected",
    [
        (["eat", "tea", "tan", "ate", "nat", "bat"], [["ate", "eat", "tea"], ["nat", "tan"], ["bat"]]),
        (["b", "a"], [["a"], ["b"]]),
        (["ab", "ba", "ab"], [["ab", "ab", "ba"]]),
        (
            ["abc", "cab", "xyz", "zyx", "yxz", "bca", "pqr"],
            [["abc", "bca", "cab"], ["xyz", "yxz", "zyx"], ["pqr"]],
        ),
        (["a", "b", "c", "ab", "ba"], [["ab", "ba"], ["a"], ["b"], ["c"]]),
        (
            ["listen", "silent", "enlist", "google", "gogole", "cat", "act", "tac", "dog"],
            [["act", "cat", "tac"], ["enlist", "listen", "silent"], ["gogole", "google"], ["dog"]],
        ),
        ([], []),
    ],
)
def test_02_group_anagrams(words, expected):
    assert group_anagrams(words) == expected


def test_02_group_anagrams_large():
    # a가 i개, b가 j개인 그룹(1 ≤ i, j ≤ 150) 22,500개. 그룹마다 "a..ab..b"와 "b..ba..a" 두 단어예요.
    # 크기가 모두 2라서 첫 단어("a"*i + "b"*j) 사전순 = i가 큰 것 먼저, 같으면 j가 작은 것 먼저예요.
    words = []
    expected = []
    for i in range(150, 0, -1):
        for j in range(1, 151):
            first, second = "a" * i + "b" * j, "b" * j + "a" * i
            words += [first, second]
            expected.append([first, second])
    random.Random(0).shuffle(words)
    assert group_anagrams(words) == expected
