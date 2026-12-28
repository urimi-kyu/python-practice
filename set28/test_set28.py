# 채점용 테스트 파일입니다. 이 파일은 고치지 마세요!
import pytest

from solution28 import snail_position, robot_walk


# 1. snail_position
@pytest.mark.parametrize(
    "n, target, expected",
    [
        (1, 1, [1, 1]),
        (3, 9, [1, 1]),
        (3, 1, [2, 2]),
        (3, 5, [3, 3]),
        (3, 8, [2, 1]),
        (5, 17, [5, 5]),
        (5, 10, [1, 2]),
        (5, 2, [2, 3]),
        (5, 22, [4, 1]),
        (5, 25, [1, 1]),
        (7, 31, [1, 7]),
        (7, 37, [7, 7]),
        (7, 43, [7, 1]),
        (7, 45, [5, 1]),
    ],
)
def test_01_snail_position(n, target, expected):
    assert snail_position(n, target) == expected


def test_01_snail_position_large():
    # n = 999: 1은 가운데, 마지막 수 n*n은 왼쪽 위 모서리예요.
    # 맨 왼쪽 줄은 위로 올라가며 커져서, (r, 1)칸에는 n*n - (r - 1)이 적혀 있어요.
    assert snail_position(999, 1) == [500, 500]
    assert snail_position(999, 999 * 999) == [1, 1]
    assert snail_position(999, 999 * 999 - 10) == [11, 1]


# 2. robot_walk
@pytest.mark.parametrize(
    "grid, r, c, d, expected",
    [
        (["000"], 0, 0, 1, 3),
        (["0"], 0, 0, 0, 1),
        (["00", "00"], 0, 0, 1, 4),
        (["0010", "0000", "0100"], 0, 0, 2, 5),
        (["0"], 0, 0, 3, 1),
        (["010"], 0, 0, 1, 1),
        (["0", "0", "0"], 1, 0, 0, 3),
        (["000", "010", "000"], 0, 0, 1, 8),
    ],
)
def test_02_robot_walk(grid, r, c, d, expected):
    assert robot_walk(grid, r, c, d) == expected


def make_spiral_corridor(n):
    # 폭이 1칸인 시계 방향 나선형 통로를 만들어요. 통로는 '0', 벽은 '1'이에요.
    g = [["1"] * n for _ in range(n)]
    dr = [-1, 0, 1, 0]
    dc = [0, 1, 0, -1]
    r = c = 0
    d = 1
    g[0][0] = "0"
    turned = 0
    while turned < 2:
        nr, nc = r + dr[d], c + dc[d]
        ar, ac = nr + dr[d], nc + dc[d]
        ok = (
            0 <= nr < n
            and 0 <= nc < n
            and g[nr][nc] == "1"
            and not (0 <= ar < n and 0 <= ac < n and g[ar][ac] == "0")
        )
        if ok:
            r, c = nr, nc
            g[r][c] = "0"
            turned = 0
        else:
            d = (d + 1) % 4
            turned += 1
    return ["".join(row) for row in g]


def test_02_robot_walk_large():
    # 301 x 301 나선형 통로예요. 로봇이 통로를 따라 안쪽 끝까지 들어가며 통로의 모든 칸을 지나가요.
    corridor = make_spiral_corridor(301)
    open_cells = sum(row.count("0") for row in corridor)
    assert open_cells > 40000
    assert robot_walk(corridor, 0, 0, 1) == open_cells


def test_02_robot_walk_empty_big():
    # 빈 격자에서는 테두리만 빙글빙글 돌아요: 2 * (N + M) - 4칸
    grid = ["0" * 500 for _ in range(500)]
    assert robot_walk(grid, 0, 0, 1) == 2 * (500 + 500) - 4
