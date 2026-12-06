# 5세트: 2문제
# 문제 설명은 problems.md 를 보세요.
# 각 함수의 `pass`를 지우고 코드를 작성하면 됩니다.

from collections import deque

def is_balanced(s):
    """1. '('와 ')'로만 된 문자열 s의 괄호가 올바르게 짝지어져 있는지 (True/False)"""
    ex = {")" : "("}
    answer = []
    for ch in s:
        if ch in ex:
            if answer:
                if answer.pop() != ex[ch]:
                    return False
            else:
                return False
        else:
            answer.append(ch)
    if answer:
        return False
    else:
        return True


def last_card(n):
    """2. 1~n번 카드에서 '맨 위 버리기 → 다음 맨 위를 맨 아래로'를 반복해 마지막에 남는 카드 번호"""
    cards = deque(range(1,n+1))
    while(len(cards) >1):
        cards.popleft()
        if len(cards) == 1:
            break
        else:
            cards.append(cards.popleft())
    return cards[0]
