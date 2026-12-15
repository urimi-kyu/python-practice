# 15세트 모범 답안 (다 풀고 나서 확인하세요)


def count_value(grid, x):
    count = 0
    for row in grid:
        for value in row:
            if value == x:
                count += 1
    return count


def transpose(grid):
    rows = len(grid)
    cols = len(grid[0])
    result = []
    for c in range(cols):
        new_row = []
        for r in range(rows):
            new_row.append(grid[r][c])
        result.append(new_row)
    return result
