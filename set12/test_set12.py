# 채점용 테스트 파일입니다. 이 파일은 고치지 마세요!
import pytest

from solution12 import closest_to_zero, rank_students


# 1. closest_to_zero
@pytest.mark.parametrize(
    "nums, expected",
    [
        ([3, -2, 5], -2),
        ([-2, 2], 2),
        ([2, -2], 2),
        ([0, 5], 0),
        ([-7], -7),
        ([4, -1, 1], 1),
        ([-3, -1, -4], -1),
    ],
)
def test_01_closest_to_zero(nums, expected):
    assert closest_to_zero(nums) == expected


# 2. rank_students
@pytest.mark.parametrize(
    "students, expected",
    [
        ([("kim", 90), ("lee", 85), ("park", 90)], ["kim", "park", "lee"]),
        ([("bob", 70), ("amy", 70)], ["amy", "bob"]),
        ([("zed", 0)], ["zed"]),
        ([], []),
        ([("c", 1), ("b", 2), ("a", 3)], ["a", "b", "c"]),
        ([("b", 5), ("a", 5), ("c", 5)], ["a", "b", "c"]),
        ([("x", -1), ("y", 0)], ["y", "x"]),
    ],
)
def test_02_rank_students(students, expected):
    assert rank_students(students) == expected
