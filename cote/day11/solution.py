# 코테 문법 Day 11 모범 답안

DR = [-1, 0, 1, 0]  # 북, 동, 남, 서 (시계 방향)
DC = [0, 1, 0, -1]


def parse_grid(text):
    lines = text.split("\n")
    n = int(lines[0].split()[0])
    return [list(map(int, line)) for line in lines[1:n + 1]]


def walk_turn(n, m, r, c, d, commands):
    for ch in commands:
        if ch == "R":
            d = (d + 1) % 4
        elif ch == "L":
            d = (d + 3) % 4  # (d - 1) % 4 와 같아요
        else:  # "F"
            nr, nc = r + DR[d], c + DC[d]
            if 0 <= nr < n and 0 <= nc < m:  # 범위 검사는 이동하기 전에
                r, c = nr, nc
    return (r, c, d)


def distinct_cells(commands):
    move = {"U": (0, 1), "D": (0, -1), "L": (-1, 0), "R": (1, 0)}
    x, y = 0, 0
    seen = {(0, 0)}
    for ch in commands:
        dx, dy = move[ch]
        x += dx
        y += dy
        seen.add((x, y))  # 튜플은 set에 넣을 수 있어요
    return len(seen)


def rotate_text(text, k):
    g = parse_grid(text)
    for _ in range(k % 4):  # 4번 돌리면 제자리
        g = [list(row) for row in zip(*g[::-1])]
    lines = [f"{len(g)} {len(g[0])}"]
    lines += ["".join(map(str, row)) for row in g]
    return "\n".join(lines)
