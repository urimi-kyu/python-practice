# 5세트: 5문제
# 문제 설명은 problems.md 를 보세요.
# 각 함수의 `pass`를 지우고 코드를 작성하면 됩니다.


def is_valid_brackets(s):
    """1. 올바른 괄호인지 판별"""
    stack = []
    pairs = {")" : "(","}" : "{", "]" : "["}
    for ch in s:
        if ch in "({[":
            stack.append(ch)
        else:
             if not stack or stack.pop() != pairs[ch]:
                 return False
    return not stack

def remove_adjacent_duplicates(s):
    """2. 바로 옆의 같은 글자 쌍을 계속 지운 결과"""
    stack = []
    for ch in s:
        if not stack:
            stack.append(ch)
        else:
            if stack[-1] == ch:
                stack.pop()
            else:
                stack.append(ch)
    return "".join(stack)


def josephus(n, k):
    """3. 요세푸스 문제: 마지막까지 살아남는 사람의 번호"""
    from collections import deque
    dq = deque()
    for i in range(1,n+1,1):
        dq.append(i)
    while(dq):
        for i in range(k-1):
            dq.rotate(-1)
        ans = dq.popleft()
    return ans


def next_greater(nums):
    """4. 각 원소의 오른쪽에 있는 첫 번째 '더 큰 수' (없으면 -1)"""
    


def largest_rectangle(heights):
    """5. 히스토그램에서 가장 큰 직사각형의 넓이"""
    pass
