# 채점용 테스트 파일입니다. 이 파일은 고치지 마세요!
import pytest

from solution11 import (
    count_paths,
    count_subsets,
    distinct_permutations,
    generate_parentheses,
    power_mod,
)


# 1. power_mod
@pytest.mark.parametrize(
    "a, n, m, expected",
    [
        (2, 10, 1000, 24),
        (3, 200, 1000, 1),
        (7, 0, 5, 1),
        (7, 0, 1, 0),
        (0, 5, 7, 0),
        (5, 1, 3, 2),
        (2, 10 ** 18, 10 ** 9 + 7, 719476260),
        (10, 10 ** 18, 13, 3),
        (123456789, 987654321, 998244353, 730701112),
    ],
)
def test_01_power_mod(a, n, m, expected):
    assert power_mod(a, n, m) == expected


# 2. generate_parentheses
@pytest.mark.parametrize(
    "n, expected",
    [
        (1, ["()"]),
        (2, ["(())", "()()"]),
        (3, ["((()))", "(()())", "(())()", "()(())", "()()()"]),
    ],
)
def test_02_generate_parentheses_small(n, expected):
    assert generate_parentheses(n) == expected


@pytest.mark.parametrize("n, count", [(4, 14), (5, 42), (6, 132), (7, 429)])
def test_02_generate_parentheses_large(n, count):
    result = generate_parentheses(n)
    assert len(result) == count
    assert result == sorted(result)
    assert len(set(result)) == count
    for text in result:
        depth = 0
        for ch in text:
            depth += 1 if ch == "(" else -1
            assert depth >= 0
        assert depth == 0 and len(text) == 2 * n


# 3. distinct_permutations
@pytest.mark.parametrize(
    "s, expected",
    [
        ("abc", ["abc", "acb", "bac", "bca", "cab", "cba"]),
        ("aab", ["aab", "aba", "baa"]),
        ("a", ["a"]),
        ("aa", ["aa"]),
        ("ba", ["ab", "ba"]),
        ("", [""]),
        ("aabb", ["aabb", "abab", "abba", "baab", "baba", "bbaa"]),
    ],
)
def test_03_distinct_permutations(s, expected):
    assert distinct_permutations(s) == expected


def test_03_distinct_permutations_count():
    assert len(distinct_permutations("abcdefg")) == 5040
    assert len(distinct_permutations("aabbccd")) == 630


# 4. count_subsets
@pytest.mark.parametrize(
    "nums, target, expected",
    [
        ([1, 2, 3, 4, 5], 5, 3),
        ([2, 3, 5, 7], 10, 2),
        ([1, 1, 1, 1], 2, 6),
        ([5], 5, 1),
        ([5], 3, 0),
        ([], 0, 1),
        ([1, 2, 3], 0, 1),
        ([2, 4, 6], 5, 0),
        ([1, 1, 2, 2], 3, 4),
        ([3, 34, 4, 12, 5, 2], 9, 2),
        ([1] * 20, 10, 184756),
    ],
)
def test_04_count_subsets(nums, target, expected):
    assert count_subsets(nums, target) == expected


# 5. count_paths
@pytest.mark.parametrize(
    "grid, expected",
    [
        ([[0]], 1),
        ([[0, 0], [0, 0]], 2),
        ([[0, 0, 0, 0]], 1),
        ([[0, 0, 0], [0, 0, 0]], 4),
        ([[0, 0, 0], [0, 0, 0], [0, 0, 0]], 12),
        ([[0, 0, 0], [0, 1, 0], [0, 0, 0]], 2),
        ([[0, 0, 0], [1, 1, 0], [0, 0, 0]], 1),
        ([[0, 0, 0], [1, 1, 1], [0, 0, 0]], 0),
        ([[0, 1], [1, 0]], 0),
        ([[1, 0], [0, 0]], 0),
        ([[0, 0, 0, 0], [0, 1, 1, 0], [0, 1, 1, 0], [0, 0, 0, 0]], 2),
        ([[0] * 4 for _ in range(4)], 184),
        ([[0] * 5 for _ in range(5)], 8512),
    ],
)
def test_05_count_paths(grid, expected):
    assert count_paths(grid) == expected
