# 28세트 모범 답안 (다 풀고 나서 확인하세요)

DR = [-1, 0, 1, 0]  # 북, 동, 남, 서 (시계 방향)
DC = [0, 1, 0, -1]


def snail_position(n, target):
    r = c = n // 2  # 0부터 센 가운데 칸
    if target == 1:
        return [r + 1, c + 1]
    value = 1
    d = 0  # 처음엔 위쪽
    length = 1  # 한 방향으로 갈 칸 수 (1, 1, 2, 2, 3, 3, ...)
    runs = 0
    while True:
        for _ in range(length):
            r += DR[d]
            c += DC[d]
            value += 1
            if value == target:
                return [r + 1, c + 1]
        d = (d + 1) % 4
        runs += 1
        if runs % 2 == 0:  # 두 번 갈 때마다 길이가 1 늘어요
            length += 1


def robot_walk(grid, r, c, d):
    n, m = len(grid), len(grid[0])
    seen = set()  # (행, 열, 방향) 상태
    cells = set()  # 서 있었던 칸
    while (r, c, d) not in seen:
        seen.add((r, c, d))
        cells.add((r, c))
        nr, nc = r + DR[d], c + DC[d]
        if 0 <= nr < n and 0 <= nc < m and grid[nr][nc] == "0":
            r, c = nr, nc
        else:
            d = (d + 1) % 4
    return len(cells)
