# 채점용 테스트 파일입니다. 이 파일은 고치지 마세요!
import pytest

from solution29 import rotate_and_fall, bomberman


# 1. rotate_and_fall
@pytest.mark.parametrize(
    "box, expected",
    [
        (["#.#", "*#."], ["*.", ".#", "##"]),
        (["#"], ["#"]),
        (["*"], ["*"]),
        (["."], ["."]),
        (["###", "###"], ["##", "##", "##"]),
        (["#*#", "#.."], [".#", ".*", "##"]),
        (["#.", "..", "#*"], ["#..", "*.#"]),
        (["#.#.", "*#.#", "..*#"], [".*.", "...", "*##", "###"]),
    ],
)
def test_01_rotate_and_fall(box, expected):
    assert rotate_and_fall(box) == expected


def test_01_rotate_and_fall_large():
    # 500 x 500 전부 돌: 돌려도 전부 돌이에요.
    box = ["#" * 500 for _ in range(500)]
    assert rotate_and_fall(box) == box
    # 맨 윗줄만 돌인 500 x 500: 돌리면 맨 오른쪽 열이 되고 아래로 모두 쌓여요(이미 바닥).
    box = ["#" * 500] + ["." * 500 for _ in range(499)]
    assert rotate_and_fall(box) == ["." * 499 + "#" for _ in range(500)]
    # 맨 아랫줄만 돌인 500 x 500: 돌리면 맨 왼쪽 열이 돼요.
    box = ["." * 500 for _ in range(499)] + ["#" * 500]
    assert rotate_and_fall(box) == ["#" + "." * 499 for _ in range(500)]


# 2. bomberman
@pytest.mark.parametrize(
    "grid, n, expected",
    [
        ([".O.", "...", "..."], 1, [".O.", "...", "..."]),
        ([".O.", "...", "..."], 2, ["OOO", "OOO", "OOO"]),
        ([".O.", "...", "..."], 3, ["...", "O.O", "OOO"]),
        (["O"], 5, ["O"]),
        (["O"], 1, ["O"]),
        (["OO", "OO"], 3, ["..", ".."]),
        (["O.O.", "....", "O..O"], 5, ["O.OO", "...O", "O.OO"]),
        (["O.O.", "....", "O..O"], 7, ["....", ".O..", "...."]),
        (["O.O.", "....", "O..O"], 9, ["O.OO", "...O", "O.OO"]),
        (["...O.", "O....", ".....", "..O.."], 3, [".O...", "..O.O", ".O.OO", "O...O"]),
    ],
)
def test_02_bomberman(grid, n, expected):
    assert bomberman(grid, n) == expected


def test_02_bomberman_huge_n():
    # n이 10억이어도 바로 끝나야 해요. 4초마다 모양이 되풀이돼요.
    grid = ["...O.", "O....", ".....", "..O.."]
    assert bomberman(grid, 10**9) == ["O" * 5] * 4
    assert bomberman(grid, 10**9 + 3) == [".O...", "..O.O", ".O.OO", "O...O"]
    assert bomberman(grid, 10**9 + 1) == grid
    big = ["O" + "." * 199 for _ in range(200)]
    assert bomberman(big, 10**9 + 3) == bomberman(big, 3)
    assert bomberman(big, 10**9 - 1) == bomberman(big, 3)
