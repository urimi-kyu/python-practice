# 채점용 테스트 파일입니다. 이 파일은 고치지 마세요!
import pytest

from solution32 import paper_perimeter, rolling_dice

GRID = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]


# 1. paper_perimeter
@pytest.mark.parametrize(
    "n, m, papers, expected",
    [
        (5, 5, [(1, 1, 2, 3)], 10),
        (1, 1, [(1, 1, 1, 1)], 4),
        (4, 4, [], 0),
        (4, 4, [(1, 1, 4, 4)], 16),
        (10, 10, [(1, 1, 3, 3), (2, 2, 3, 3)], 16),
        (3, 3, [(1, 1, 1, 3), (3, 1, 1, 3), (2, 1, 1, 1), (2, 3, 1, 1)], 16),
        (5, 5, [(1, 1, 1, 1), (3, 3, 1, 1)], 8),
        (1, 4, [(1, 1, 1, 2), (1, 3, 1, 2)], 10),
        (3, 3, [(1, 1, 3, 1), (3, 1, 1, 3)], 12),
        (5, 5, [(2, 2, 2, 2), (2, 2, 2, 2)], 8),
    ],
)
def test_01_paper_perimeter(n, m, papers, expected):
    assert paper_perimeter(n, m, papers) == expected


def test_01_paper_perimeter_large():
    # 10 x 10짜리 색종이 100장으로 100 x 100 도화지를 빈틈없이 덮으면 둘레는 400
    tiles = [(1 + (k % 10) * 10, 1 + (k // 10) * 10, 10, 10) for k in range(100)]
    assert paper_perimeter(100, 100, tiles) == 400
    # 빗 모양: 홀수 행마다 가로줄 + 오른쪽 세로줄 하나
    comb = [(r, 1, 1, 100) for r in range(1, 101, 2)] + [(2, 100, 99, 1)]
    assert paper_perimeter(100, 100, comb) == 10102


# 2. rolling_dice
@pytest.mark.parametrize(
    "n, m, board, r, c, moves, expected",
    [
        (3, 3, GRID, 1, 1, "EESSWWNN", [0, 0, 0, 3, 0, 9, 0, 7]),
        (3, 3, GRID, 2, 2, "WWNNEESS", [0, 0, 0, 1, 0, 3]),
        (1, 3, [[1, 2, 3]], 1, 1, "EEWWEW", [0, 0, 0, 3, 0, 3]),
        (3, 3, GRID, 1, 1, "NWEEEE", [0, 0]),
        (4, 2, [[0, 1], [2, 0], [3, 4], [0, 6]], 2, 1, "SSSENNNWSS", [0, 0, 0, 0, 6, 4, 0, 6, 0]),
        (3, 3, GRID, 3, 3, "SENWWSEEN", [0, 0, 6, 0, 0, 7, 6]),
        (1, 1, [[5]], 1, 1, "ENWS", []),
    ],
)
def test_02_rolling_dice(n, m, board, r, c, moves, expected):
    assert rolling_dice(n, m, board, r, c, moves) == expected


def test_02_rolling_dice_large():
    n = m = 20
    board = [[(i * 7 + j * 3) % 10 for j in range(m)] for i in range(n)]
    moves = ("EESSWWNNSEWNNESW" * 70)[:1000]
    result = rolling_dice(n, m, board, 10, 10, moves)
    assert len(result) == 1000
    assert sum(result) == 5374
    assert result[:8] == [0, 0, 0, 6, 0, 0, 0, 4]
    assert result[-6:] == [7, 7, 7, 3, 7, 7]
