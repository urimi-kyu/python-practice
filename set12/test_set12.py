# 채점용 테스트 파일입니다. 이 파일은 고치지 마세요!
import pytest

from solution12 import (
    merge_intervals,
    rle_encode,
    rotate_list,
    three_sum_count,
    trap_rain_water,
)


# 1. rle_encode
@pytest.mark.parametrize(
    "s, expected",
    [
        ("aaabcc", "a3b1c2"),
        ("abc", "a1b1c1"),
        ("zzzz", "z4"),
        ("aabbaa", "a2b2a2"),
        ("", ""),
        ("a", "a1"),
        ("a" * 12 + "b", "a12b1"),
    ],
)
def test_01_rle_encode(s, expected):
    assert rle_encode(s) == expected


# 2. rotate_list
@pytest.mark.parametrize(
    "nums, k, expected",
    [
        ([1, 2, 3, 4, 5], 2, [4, 5, 1, 2, 3]),
        ([1, 2, 3], 0, [1, 2, 3]),
        ([1, 2, 3], 3, [1, 2, 3]),
        ([1, 2, 3], 4, [3, 1, 2]),
        ([], 5, []),
        ([7], 100, [7]),
        ([1, 2, 3, 4], 7, [2, 3, 4, 1]),
    ],
)
def test_02_rotate_list(nums, k, expected):
    original = list(nums)
    assert rotate_list(nums, k) == expected
    assert nums == original


# 3. three_sum_count
@pytest.mark.parametrize(
    "nums, expected",
    [
        ([-1, 0, 1, 2, -1, -4], 2),
        ([0, 0, 0, 0], 1),
        ([0, 1, 1], 0),
        ([1, 2, 3], 0),
        ([-2, 0, 1, 1, 2], 2),
        ([0, 0], 0),
        ([], 0),
        ([-4, -2, -2, -2, 0, 1, 2, 2, 2, 3, 3, 4, 4, 6, 6], 6),
    ],
)
def test_03_three_sum_count(nums, expected):
    assert three_sum_count(nums) == expected


# 4. merge_intervals
@pytest.mark.parametrize(
    "intervals, expected",
    [
        ([[1, 3], [2, 6], [8, 10], [15, 18]], [[1, 6], [8, 10], [15, 18]]),
        ([[1, 4], [4, 5]], [[1, 5]]),
        ([[1, 2], [3, 4]], [[1, 2], [3, 4]]),
        ([[5, 6], [1, 10]], [[1, 10]]),
        ([[3, 4], [1, 2], [2, 3]], [[1, 4]]),
        ([[7, 7]], [[7, 7]]),
        ([], []),
        ([[1, 10], [2, 3], [4, 5], [11, 12]], [[1, 10], [11, 12]]),
    ],
)
def test_04_merge_intervals(intervals, expected):
    assert merge_intervals(intervals) == expected


# 5. trap_rain_water
_BIG_VALLEY = [100000] + [0] * 99998 + [100000]  # 큰 골짜기 (막대 10만 개)


@pytest.mark.parametrize(
    "heights, expected",
    [
        ([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1], 6),
        ([4, 2, 0, 3, 2, 5], 9),
        ([3, 0, 3], 3),
        ([1, 2, 3, 4], 0),
        ([5], 0),
        ([], 0),
        ([2, 0, 2, 0, 2], 4),
        (_BIG_VALLEY, 100000 * 99998),
    ],
)
def test_05_trap_rain_water(heights, expected):
    assert trap_rain_water(heights) == expected
