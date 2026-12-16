# 15세트: 2문제
# 문제 설명은 problems.md 를 보세요.
# 각 함수의 `pass`를 지우고 코드를 작성하면 됩니다.


def count_value(grid, x):
    """1. 2차원 리스트에서 값이 x인 칸의 개수 (예: [[1, 2, 3], [4, 2, 6]], 2 -> 2)"""
    answer = 0
    for i in range(len(grid)):
        for j in grid[i]:
            if x == j:
                answer += 1
    return answer


def transpose(grid):
    """2. 행과 열을 바꾼 2차원 리스트 (예: [[1, 2, 3], [4, 5, 6]] -> [[1, 4], [2, 5], [3, 6]])"""
    row = len(grid)
    col = len(grid[0])
    answer = []
    for i in range(col):
        result = []
        for j in range(row):
                result.append(grid[j][i])
        answer.append(result)
    return answer
