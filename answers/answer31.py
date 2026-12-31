# 31세트 모범 답안 (다 풀고 나서 확인하세요)
from collections import deque


def omok(board):
    n = len(board)
    dr = [0, 1, 1, -1]  # →, ↓, ↘, ↗  (모두 시작 돌이 가장 왼쪽, 세로는 가장 위)
    dc = [1, 0, 1, 1]

    # 열 먼저, 그다음 행 순서로 훑으면 처음 발견한 오목이 "가장 왼쪽(같으면 위)"이에요
    for j in range(n):
        for i in range(n):
            color = board[i][j]
            if color == 0:
                continue
            for d in range(4):
                # 반대 방향 이웃이 같은 색이면 줄의 한가운데라서 시작점이 아니에요
                pr, pc = i - dr[d], j - dc[d]
                if 0 <= pr < n and 0 <= pc < n and board[pr][pc] == color:
                    continue
                cnt = 0
                r, c = i, j
                while 0 <= r < n and 0 <= c < n and board[r][c] == color:
                    cnt += 1
                    r += dr[d]
                    c += dc[d]
                if cnt == 5:
                    return (color, i + 1, j + 1)
    return (0, 0, 0)


def snake_game(n, apples, moves):
    dr = {"U": -1, "D": 1, "L": 0, "R": 0}
    dc = {"U": 0, "D": 0, "L": -1, "R": 1}

    body = deque([(1, 1)])  # 꼬리가 왼쪽, 머리가 오른쪽
    on_body = {(1, 1)}      # 몸이 있는 칸 (in이 O(1))
    apple = set(apples)

    for sec, ch in enumerate(moves, 1):
        r, c = body[-1]
        nr, nc = r + dr[ch], c + dc[ch]
        # 꼬리를 빼기 전에 검사해요 (꼬리 칸으로 가도 부딪혀요)
        if not (1 <= nr <= n and 1 <= nc <= n) or (nr, nc) in on_body:
            return (sec, len(body))
        body.append((nr, nc))
        on_body.add((nr, nc))
        if (nr, nc) in apple:
            apple.discard((nr, nc))  # 사과를 먹으면 꼬리는 그대로
        else:
            tail = body.popleft()
            on_body.discard(tail)
    return (len(moves), len(body))
