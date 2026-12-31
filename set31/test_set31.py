# 채점용 테스트 파일입니다. 이 파일은 고치지 마세요!
import pytest

from solution31 import omok, snake_game


def stones(n, *groups):
    """n x n 빈 판을 만들고 (색, [(행, 열), ...]) 묶음대로 돌을 놓아요. 행/열은 1부터예요."""
    board = [[0] * n for _ in range(n)]
    for color, cells in groups:
        for r, c in cells:
            board[r - 1][c - 1] = color
    return board


def line(r, c, dr, dc, k):
    """(r, c)에서 (dr, dc) 방향으로 k개 칸"""
    return [(r + dr * t, c + dc * t) for t in range(k)]


# 1. omok
@pytest.mark.parametrize(
    "board, expected",
    [
        (stones(5), (0, 0, 0)),
        (stones(7, (1, line(3, 2, 0, 1, 5))), (1, 3, 2)),
        (stones(7, (2, line(1, 4, 1, 0, 5))), (2, 1, 4)),
        (stones(7, (1, line(2, 2, 1, 1, 5))), (1, 2, 2)),
        (stones(7, (2, line(6, 1, -1, 1, 5))), (2, 6, 1)),
        (stones(7, (1, line(3, 1, 0, 1, 6))), (0, 0, 0)),
        (stones(7, (1, line(3, 1, 0, 1, 4))), (0, 0, 0)),
        (stones(7, (1, line(4, 2, 0, 1, 5)), (2, [(4, 1), (4, 7)])), (1, 4, 2)),
        (stones(8, (1, line(1, 1, 0, 1, 6) + line(2, 8, 1, 0, 5))), (1, 2, 8)),
        (stones(8, (1, line(6, 3, 0, 1, 5) + line(1, 1, 1, 0, 5))), (1, 1, 1)),
        (stones(4, (1, line(1, 1, 0, 1, 4) + line(2, 1, 0, 1, 4) + line(3, 1, 0, 1, 4) + line(4, 1, 0, 1, 4))), (0, 0, 0)),
        (stones(8, (2, line(1, 1, 1, 1, 6))), (0, 0, 0)),
        (stones(8, (2, line(7, 1, -1, 1, 6))), (0, 0, 0)),
        (stones(7, (1, line(2, 1, 0, 1, 5) + [(2, 7)])), (1, 2, 1)),
        (stones(7, (1, line(1, 3, 1, 1, 5) + line(7, 1, 0, 1, 5))), (1, 7, 1)),
        (stones(8, (1, line(2, 3, 0, 1, 5) + line(4, 3, 1, 0, 5))), (1, 2, 3)),
        (stones(5, (1, line(5, 1, 0, 1, 5))), (1, 5, 1)),
        (stones(6, (2, line(1, 1, 0, 1, 6))), (0, 0, 0)),
    ],
)
def test_01_omok(board, expected):
    assert omok(board) == expected


def test_01_omok_large():
    n = 500
    # 무늬가 반복되지만 같은 색이 5개 이상 이어지지 않는 판이에요 (오목이 하나도 없어요)
    board = [[1 + ((i * 3 + j * 5) % 7 < 3) for j in range(n)] for i in range(n)]
    assert omok(board) == (0, 0, 0)
    # 오른쪽 아래 구석에 정확히 5개짜리 줄 하나 (왼쪽 끝은 반대 색으로 막아 둬요)
    for t in range(5):
        board[n - 1][n - 5 + t] = 1
    board[n - 1][n - 6] = 2
    assert omok(board) == (1, n, n - 4)
    # 한가운데에 6개짜리 줄을 만들어도 오목이 아니에요 → 답은 그대로
    for t in range(6):
        board[250][100 + t] = 2
    board[250][99] = 1
    board[250][106] = 1
    assert omok(board) == (1, n, n - 4)


# 2. snake_game
@pytest.mark.parametrize(
    "n, apples, moves, expected",
    [
        (3, [(1, 2)], "RR", (2, 2)),
        (3, [(1, 2)], "RL", (2, 2)),
        (3, [], "L", (1, 1)),
        (3, [], "U", (1, 1)),
        (3, [(1, 2), (2, 2)], "RDLU", (4, 3)),
        (3, [], "RRR", (3, 1)),
        (1, [], "D", (1, 1)),
        (2, [(1, 2), (2, 2), (2, 1)], "RDLU", (4, 4)),
        (2, [(1, 2), (2, 2)], "RDLU", (4, 3)),
        (5, [(1, 2), (1, 3)], "RRL", (3, 3)),
        (3, [(3, 3)], "RR", (2, 1)),
        (3, [(2, 1)], "DU", (2, 2)),
        (3, [], "RL", (2, 1)),
        (3, [(1, 2)], "RDLU", (4, 2)),
        (2, [], "RR", (2, 1)),
    ],
)
def test_02_snake_game(n, apples, moves, expected):
    assert snake_game(n, apples, moves) == expected


def test_02_snake_game_large():
    # 300 x 300 판의 모든 칸에 사과가 있고, 뱀이 지그재그로 판 전체를 먹어요 → 길이 90000
    n = 300
    apples = [(r, c) for r in range(1, n + 1) for c in range(1, n + 1) if (r, c) != (1, 1)]
    moves = ""
    for r in range(1, n + 1):
        moves += ("R" if r % 2 == 1 else "L") * (n - 1)
        if r < n:
            moves += "D"
    assert len(moves) == 89999
    assert snake_game(n, apples, moves) == (89999, 90000)
    # 마지막 칸(300, 1)에서 한 번 더 아래로 가면 판 밖
    assert snake_game(n, apples, moves + "D") == (90000, 90000)
    # 첫 줄 사과를 모두 먹어 길이 300이 된 뒤, 한 줄 내려갔다 올라오면 자기 몸에 부딪혀요
    apples = [(1, c) for c in range(2, n + 1)]
    assert snake_game(n, apples, "R" * 299 + "DLU") == (302, 300)
    # 사과 없이 오른쪽-왼쪽을 10만 번 오가도 길이 1 그대로 살아남아요
    assert snake_game(1000, [], "RL" * 50000) == (100000, 1)
