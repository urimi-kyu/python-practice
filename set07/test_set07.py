# 채점용 테스트 파일입니다. 이 파일은 고치지 마세요!
import pytest

from solution07 import row_sums, diagonal_sum


# 1. row_sums
@pytest.mark.parametrize(
    "grid, expected",
    [
        ([[1, 2, 3], [4, 5, 6]], [6, 15]),
        ([[10]], [10]),
        ([[1, -1], [0, 0], [7, 3]], [0, 0, 10]),
        ([], []),
        ([[5, 5, 5, 5]], [20]),
        ([[1], [2], [3]], [1, 2, 3]),
    ],
)
def test_01_row_sums(grid, expected):
    assert row_sums(grid) == expected


# 2. diagonal_sum
@pytest.mark.parametrize(
    "grid, expected",
    [
        ([[1, 2], [3, 4]], 10),
        ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 25),
        ([[7]], 7),
        ([], 0),
        ([[1, 0, 0, 2], [0, 3, 4, 0], [0, 5, 6, 0], [7, 0, 0, 8]], 36),
        ([[-1, 2], [3, -4]], 0),
    ],
)
def test_02_diagonal_sum(grid, expected):
    assert diagonal_sum(grid) == expected
