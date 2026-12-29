# 코테 문법 Day 08 모범 답안

DR = [-1, 0, 1, 0]  # 북, 동, 남, 서
DC = [0, 1, 0, -1]


def neighbors(n, m, r, c):
    result = []
    for d in range(4):
        nr, nc = r + DR[d], c + DC[d]
        if 0 <= nr < n and 0 <= nc < m:  # 범위 검사를 먼저
            result.append((nr, nc))
    return result


def count_ones(grid, r, c):
    n, m = len(grid), len(grid[0])
    cnt = 0
    for d in range(4):
        nr, nc = r + DR[d], c + DC[d]
        if 0 <= nr < n and 0 <= nc < m and grid[nr][nc] == 1:
            cnt += 1
    return cnt


def final_position(n, m, r, c, commands):
    move = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}
    for ch in commands:
        nr, nc = r + move[ch][0], c + move[ch][1]
        if 0 <= nr < n and 0 <= nc < m:  # 밖으로 나가면 무시
            r, c = nr, nc
    return (r, c)


def spread_once(grid):
    n = len(grid)
    new = [row[:] for row in grid]  # 읽기는 원본, 쓰기는 복사본
    for r in range(n):
        for c in range(len(grid[r])):
            if grid[r][c] == 1:
                for nr, nc in neighbors(n, len(grid[r]), r, c):
                    new[nr][nc] = 1
    return new
