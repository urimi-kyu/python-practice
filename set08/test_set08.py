# 채점용 테스트 파일입니다. 이 파일은 고치지 마세요!
import pytest

from solution08 import final_position, max_passengers


# 1. final_position
@pytest.mark.parametrize(
    "commands, expected",
    [
        ("UURR", (2, 2)),
        ("UD", (0, 0)),
        ("LLD", (-2, -1)),
        ("", (0, 0)),
        ("R", (1, 0)),
        ("DDDLRRU", (1, -2)),
    ],
)
def test_01_final_position(commands, expected):
    assert final_position(commands) == expected


# 2. max_passengers
@pytest.mark.parametrize(
    "stops, expected",
    [
        ([(0, 32), (3, 13), (28, 25), (39, 0)], 42),
        ([(0, 5)], 5),
        ([(0, 3), (3, 0)], 3),
        ([], 0),
        ([(0, 0), (0, 0)], 0),
        ([(0, 10), (10, 20), (5, 0), (15, 7)], 20),
    ],
)
def test_02_max_passengers(stops, expected):
    assert max_passengers(stops) == expected
