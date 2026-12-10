# 8세트: 2문제
# 문제 설명은 problems.md 를 보세요.
# 각 함수의 `pass`를 지우고 코드를 작성하면 됩니다.


def final_position(commands):
    """1. 'U','D','L','R' 명령을 따라 이동한 최종 (x, y) 좌표"""
    x = 0
    y = 0
    for ch in commands:
        if ch == 'U':
            y += 1
        elif ch == 'D':
            y -= 1
        elif ch == 'R':
            x -= 1
        else:
            x -= 1
    return (x,y)


def max_passengers(stops):
    """2. 역마다 (내리는 수, 타는 수)가 주어질 때, 탄 직후 인원의 최댓값"""
    now = 0
    Best = 0
    for leave,ride in stops:
        now = now - leave + ride
        if now > Best:
            Best = now
    return Best
