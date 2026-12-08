# 8세트 모범 답안 (다 풀고 나서 확인하세요)


def final_position(commands):
    x = 0
    y = 0
    for c in commands:
        if c == 'U':
            y += 1
        elif c == 'D':
            y -= 1
        elif c == 'R':
            x += 1
        elif c == 'L':
            x -= 1
    return (x, y)


def max_passengers(stops):
    now = 0
    best = 0
    for out, inn in stops:
        now = now - out + inn
        if now > best:
            best = now
    return best
