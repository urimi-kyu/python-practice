# 5세트 모범 답안 (다 풀고 나서 확인하세요)
from collections import deque


def is_balanced(s):
    open_count = 0
    for ch in s:
        if ch == "(":
            open_count += 1
        else:
            if open_count == 0:
                return False
            open_count -= 1
    return open_count == 0


def last_card(n):
    cards = deque(range(1, n + 1))
    while len(cards) > 1:
        cards.popleft()
        if len(cards) > 1:
            cards.append(cards.popleft())
    return cards[0]
