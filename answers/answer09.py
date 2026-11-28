# 9세트 모범 답안 (다 풀고 나서 확인하세요)
from collections import deque


def min_coins(amount, coins):
    count = 0
    for coin in reversed(coins):
        count += amount // coin
        amount %= coin
    return count


def final_position(n, commands):
    moves = {"L": (0, -1), "R": (0, 1), "U": (-1, 0), "D": (1, 0)}
    r, c = 1, 1
    for ch in commands:
        dr, dc = moves[ch]
        nr, nc = r + dr, c + dc
        if 1 <= nr <= n and 1 <= nc <= n:
            r, c = nr, nc
    return (r, c)


def can_jump(nums):
    farthest = 0
    for i, jump in enumerate(nums):
        if i > farthest:
            return False
        farthest = max(farthest, i + jump)
        if farthest >= len(nums) - 1:
            return True
    return True


def max_meetings(meetings):
    count = 0
    last_end = None
    for start, end in sorted(meetings, key=lambda m: (m[1], m[0])):
        if last_end is None or start >= last_end:
            count += 1
            last_end = end
    return count


def bridge_time(bridge_length, weight, trucks):
    if not trucks:
        return 0
    bridge = deque([0] * bridge_length)
    on_bridge = 0
    time = 0
    i = 0
    while i < len(trucks):
        time += 1
        on_bridge -= bridge.popleft()
        if on_bridge + trucks[i] <= weight:
            bridge.append(trucks[i])
            on_bridge += trucks[i]
            i += 1
        else:
            bridge.append(0)
    return time + bridge_length
