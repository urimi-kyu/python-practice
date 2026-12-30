# 30세트 모범 답안 (다 풀고 나서 확인하세요)


def bingo_turn(board, calls, k):
    n = len(board)
    # 값 -> (행, 열): 한 번만 만들어 두면 "이 수는 어디 있지?"가 O(1)
    pos = {}
    for i in range(n):
        for j in range(n):
            pos[board[i][j]] = (i, j)

    row = [0] * n  # 행마다 지워진 칸 수
    col = [0] * n  # 열마다 지워진 칸 수
    diag = 0       # 왼쪽 위 -> 오른쪽 아래
    anti = 0       # 오른쪽 위 -> 왼쪽 아래
    done = 0       # 완성된 줄 수

    for turn, v in enumerate(calls, 1):
        i, j = pos[v]
        row[i] += 1
        if row[i] == n:
            done += 1
        col[j] += 1
        if col[j] == n:
            done += 1
        if i == j:
            diag += 1
            if diag == n:
                done += 1
        if i + j == n - 1:
            anti += 1
            if anti == n:
                done += 1
        if done >= k:
            return turn
    return -1


def robot_sim(r, c, robots, commands):
    dr = [-1, 0, 1, 0]  # N, E, S, W (시계 방향 순서)
    dc = [0, 1, 0, -1]
    dir_no = {"N": 0, "E": 1, "S": 2, "W": 3}

    # 1번부터 쓰려고 0번 자리는 비워 둬요
    row = [0]
    col = [0]
    face = [0]
    at = {}  # (행, 열) -> 로봇 번호
    for idx, (rr, cc, d) in enumerate(robots, 1):
        row.append(rr)
        col.append(cc)
        face.append(dir_no[d])
        at[(rr, cc)] = idx

    for no, kind, times in commands:
        if kind == "L":
            face[no] = (face[no] - times) % 4
        elif kind == "R":
            face[no] = (face[no] + times) % 4
        else:  # 'F'
            for _ in range(times):
                nr = row[no] + dr[face[no]]
                nc = col[no] + dc[face[no]]
                if not (1 <= nr <= r and 1 <= nc <= c):
                    return f"WALL {no}"
                if (nr, nc) in at:
                    return f"CRASH {no} {at[(nr, nc)]}"
                del at[(row[no], col[no])]
                row[no], col[no] = nr, nc
                at[(nr, nc)] = no
    return "OK"
