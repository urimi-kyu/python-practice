# 29세트 모범 답안 (다 풀고 나서 확인하세요)


def rotate_and_fall(box):
    n, m = len(box), len(box[0])
    # 1) 시계 방향 90도 회전: 새 격자는 m행 n열, new[i][j] = box[n-1-j][i]
    new = [[box[n - 1 - j][i] for j in range(n)] for i in range(m)]
    # 2) 열마다 아래에서 위로 훑으며 돌을 떨어뜨려요
    for j in range(n):
        bottom = m - 1  # 다음 돌이 멈출 자리
        for i in range(m - 1, -1, -1):
            if new[i][j] == "*":
                bottom = i - 1  # 장애물 바로 위가 새 바닥
            elif new[i][j] == "#":
                new[i][j] = "."
                new[bottom][j] = "#"
                bottom -= 1
    return ["".join(row) for row in new]


def bomberman(grid, n):
    r, c = len(grid), len(grid[0])
    if n == 1:
        return list(grid)
    if n % 2 == 0:
        return ["O" * c for _ in range(r)]

    def explode(g):
        # 지금 있는 폭탄이 터지고, 나머지 칸 전부에 새 폭탄이 놓인 상태를 돌려줘요
        res = [["O"] * c for _ in range(r)]
        for i in range(r):
            for j in range(c):
                if g[i][j] == "O":
                    res[i][j] = "."
                    for di, dj in ((-1, 0), (0, 1), (1, 0), (0, -1)):
                        ni, nj = i + di, j + dj
                        if 0 <= ni < r and 0 <= nj < c:
                            res[ni][nj] = "."
        return ["".join(row) for row in res]

    # 3초 뒤, 5초 뒤 모양이 4초마다 되풀이돼요
    first = explode(grid)  # 3초 (7초, 11초, ...)
    if n % 4 == 3:
        return first
    return explode(first)  # 5초 (9초, 13초, ...)
