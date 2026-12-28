# 코테 문법 Day 07 모범 답안


def make_grid(n, m, value):
    return [[value] * m for _ in range(n)]  # 바깥은 매번 새로 (* n 금지)


def add_grids(a, b):
    return [[x + y for x, y in zip(ra, rb)] for ra, rb in zip(a, b)]


def mirror(grid):
    return [row[::-1] for row in grid]  # 행마다 새 리스트 → 원본은 그대로


def rank_rows(grid):
    return sorted(range(len(grid)), key=lambda i: (-sum(grid[i]), i))
