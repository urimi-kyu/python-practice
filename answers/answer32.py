# 32세트 모범 답안 (다 풀고 나서 확인하세요)


def paper_perimeter(n, m, papers):
    grid = [[0] * m for _ in range(n)]  # [[0] * m] * n 이 아니에요!
    for r, c, h, w in papers:
        for i in range(r - 1, r - 1 + h):
            for j in range(c - 1, c - 1 + w):
                grid[i][j] = 1

    dr = [-1, 1, 0, 0]
    dc = [0, 0, -1, 1]
    total = 0
    for i in range(n):
        for j in range(m):
            if grid[i][j] == 0:
                continue
            for d in range(4):
                ni, nj = i + dr[d], j + dc[d]
                # 판 밖이거나 빈칸이면 그쪽 변이 둘레예요
                if not (0 <= ni < n and 0 <= nj < m) or grid[ni][nj] == 0:
                    total += 1
    return total


def rolling_dice(n, m, board, r, c, moves):
    # 주사위: top, bottom, north, south, west, east 여섯 면 (처음엔 모두 0)
    top = bottom = north = south = west = east = 0
    dr = {"E": 0, "W": 0, "N": -1, "S": 1}
    dc = {"E": 1, "W": -1, "N": 0, "S": 0}
    r -= 1
    c -= 1
    board = [row[:] for row in board]  # 원본 board는 건드리지 않아요
    tops = []
    for ch in moves:
        nr, nc = r + dr[ch], c + dc[ch]
        if not (0 <= nr < n and 0 <= nc < m):
            continue  # 판 밖이면 무시 (기록도 안 해요)
        r, c = nr, nc
        if ch == "E":
            top, east, bottom, west = west, top, east, bottom
        elif ch == "W":
            top, west, bottom, east = east, top, west, bottom
        elif ch == "N":
            top, north, bottom, south = south, top, north, bottom
        else:
            top, south, bottom, north = north, top, south, bottom
        if board[r][c] == 0:
            board[r][c] = bottom
        else:
            bottom = board[r][c]
            board[r][c] = 0
        tops.append(top)
    return tops
