# 코테 문법 Day 09 모범 답안

DR = [-1, 0, 1, 0]  # 북, 동, 남, 서
DC = [0, 1, 0, -1]


def transpose(grid):
    return [list(row) for row in zip(*grid)]


def rotate_cw(grid):
    return [list(row) for row in zip(*grid[::-1])]  # 행 순서 뒤집기 → 전치


def shift_right(arr, k):
    n = len(arr)
    if n == 0:
        return []
    k %= n  # 음수·아주 큰 k도 0 <= k < n
    return arr[n - k:] + arr[:n - k]  # k == 0이어도 안전


def rotate_then_count(grid, k, r, c):
    g = grid
    for _ in range(k % 4):  # 4번 돌리면 제자리
        g = rotate_cw(g)
    n, m = len(g), len(g[0])
    cnt = 0
    for d in range(4):
        nr, nc = r + DR[d], c + DC[d]
        if 0 <= nr < n and 0 <= nc < m and g[nr][nc] == 1:
            cnt += 1
    return cnt
