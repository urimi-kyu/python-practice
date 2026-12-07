# 7세트 모범 답안 (다 풀고 나서 확인하세요)


def row_sums(grid):
    result = []
    for row in grid:
        result.append(sum(row))
    return result


def diagonal_sum(grid):
    n = len(grid)
    total = 0
    for i in range(n):
        total += grid[i][i]
        if i != n - 1 - i:
            total += grid[i][n - 1 - i]
    return total
