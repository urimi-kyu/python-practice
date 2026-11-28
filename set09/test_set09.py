# 채점용 테스트 파일입니다. 이 파일은 고치지 마세요!
import pytest

from solution09 import (
    bridge_time,
    can_jump,
    final_position,
    max_meetings,
    min_coins,
)


# 1. min_coins
@pytest.mark.parametrize(
    "amount, coins, expected",
    [
        (1260, [1, 10, 50, 100, 500], 6),
        (7, [1, 5, 10], 3),
        (1000, [1, 5, 10, 50, 100, 500], 2),
        (0, [1, 5], 0),
        (4, [1], 4),
        (499, [1, 5, 10, 50, 100, 500], 14),
        (3999, [1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048], 10),
    ],
)
def test_01_min_coins(amount, coins, expected):
    assert min_coins(amount, coins) == expected


# 2. final_position
@pytest.mark.parametrize(
    "n, commands, expected",
    [
        (5, "RRRUDD", (3, 4)),
        (3, "DDDRRR", (3, 3)),
        (3, "LLUU", (1, 1)),
        (1, "RDLU", (1, 1)),
        (4, "", (1, 1)),
        (4, "RDRDRDRD", (4, 4)),
        (2, "RDLUUL", (1, 1)),
    ],
)
def test_02_final_position(n, commands, expected):
    assert final_position(n, commands) == expected


# 3. can_jump
@pytest.mark.parametrize(
    "nums, expected",
    [
        ([2, 3, 1, 1, 4], True),
        ([3, 2, 1, 0, 4], False),
        ([0], True),
        ([0, 1], False),
        ([1, 1, 0, 1], False),
        ([5, 0, 0, 0, 0, 0], True),
        ([1, 0], True),
    ],
)
def test_03_can_jump(nums, expected):
    assert can_jump(nums) is expected


# 4. max_meetings
@pytest.mark.parametrize(
    "meetings, expected",
    [
        (
            [(1, 4), (3, 5), (0, 6), (5, 7), (3, 8), (5, 9), (6, 10),
             (8, 11), (8, 12), (2, 13), (12, 14)],
            4,
        ),
        ([(1, 2), (2, 3), (3, 4)], 3),
        ([(1, 10), (2, 3), (4, 5)], 2),
        ([(1, 5), (1, 5), (1, 5)], 1),
        ([], 0),
        ([(0, 1)], 1),
        ([(5, 6), (1, 3), (3, 5), (2, 4)], 3),
    ],
)
def test_04_max_meetings(meetings, expected):
    assert max_meetings(meetings) == expected


# 5. bridge_time
@pytest.mark.parametrize(
    "bridge_length, weight, trucks, expected",
    [
        (2, 10, [7, 4, 5, 6], 8),
        (100, 100, [10], 101),
        (100, 100, [10] * 10, 110),
        (1, 1, [1, 1, 1], 4),
        (5, 10, [], 0),
        (3, 10, [10, 10, 10], 10),
        (100, 100, [1] * 10000, 10100),
    ],
)
def test_05_bridge_time(bridge_length, weight, trucks, expected):
    assert bridge_time(bridge_length, weight, trucks) == expected
