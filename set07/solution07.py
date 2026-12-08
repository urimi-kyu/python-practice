# 7세트: 2문제
# 문제 설명은 problems.md 를 보세요.
# 각 함수의 `pass`를 지우고 코드를 작성하면 됩니다.


def row_sums(grid):
    """1. 2차원 리스트에서 각 행의 합을 담은 리스트"""
    return [sum(row) for row in grid]


def diagonal_sum(grid):
    """2. 정사각형 2차원 리스트의 두 대각선 합 (겹치는 칸은 한 번만)"""
    n = len(grid)
    total = 0
    for i in range(n):
        total += grid[i][i]
        if i != n-1-i:
            total += grid[i][n-1-i]
    return total 

