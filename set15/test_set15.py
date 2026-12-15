# 채점용 테스트 파일입니다. 이 파일은 고치지 마세요!
import pytest

from solution15 import count_value, transpose


# 1. count_value
@pytest.mark.parametrize(
    "grid, x, expected",
    [
        ([[1, 2, 3], [4, 2, 6]], 2, 2),
        ([[1, 2], [3, 4]], 5, 0),
        ([[7, 7, 7], [7, 7, 7]], 7, 6),
        ([[0, 1], [1, 0], [0, 0]], 0, 4),
        ([[9]], 9, 1),
        ([], 3, 0),
    ],
)
def test_01_count_value(grid, x, expected):
    assert count_value(grid, x) == expected


# 2. transpose
@pytest.mark.parametrize(
    "grid, expected",
    [
        ([[1, 2, 3], [4, 5, 6]], [[1, 4], [2, 5], [3, 6]]),
        ([[1, 2], [3, 4]], [[1, 3], [2, 4]]),
        ([[1, 2, 3]], [[1], [2], [3]]),
        ([[1], [2], [3]], [[1, 2, 3]]),
        ([[5]], [[5]]),
        ([[1, 2], [3, 4], [5, 6]], [[1, 3, 5], [2, 4, 6]]),
    ],
)
def test_02_transpose(grid, expected):
    assert transpose(grid) == expected
