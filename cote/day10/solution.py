# 코테 문법 Day 10 모범 답안

DR4 = [-1, 0, 1, 0]  # 상, 우, 하, 좌
DC4 = [0, 1, 0, -1]
DR8 = [-1, -1, -1, 0, 0, 1, 1, 1]
DC8 = [-1, 0, 1, -1, 1, -1, 0, 1]


def copy_grid(grid):
    return [row[:] for row in grid]  # grid[:]는 행을 공유해요


def spread_once(grid):
    n, m = len(grid), len(grid[0])
    new = [row[:] for row in grid]  # 쓰기는 new에만
    for r in range(n):
        for c in range(m):
            if grid[r][c] == 1:  # 읽기는 옛 grid에서만
                for d in range(4):
                    nr, nc = r + DR4[d], c + DC4[d]
                    if 0 <= nr < n and 0 <= nc < m:
                        new[nr][nc] = 1
    return new


def life_step(grid):
    n, m = len(grid), len(grid[0])
    new = [[0] * m for _ in range(n)]
    for r in range(n):
        for c in range(m):
            alive = 0
            for d in range(8):
                nr, nc = r + DR8[d], c + DC8[d]
                if 0 <= nr < n and 0 <= nc < m:
                    alive += grid[nr][nc]
            if grid[r][c] == 1:
                new[r][c] = 1 if alive in (2, 3) else 0
            else:
                new[r][c] = 1 if alive == 3 else 0
    return new


def spread_then_rotate(grid, t, k):
    g = grid
    for _ in range(t):
        new = spread_once(g)
        if new == g:  # 더는 안 변하면 남은 턴도 똑같아요
            break
        g = new
    for _ in range(k % 4):  # 4번 돌리면 제자리
        g = [list(row) for row in zip(*g[::-1])]
    return [row[:] for row in g]  # t = k % 4 = 0이어도 원본과 행을 공유하지 않게
