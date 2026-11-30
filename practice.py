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
print(josephus(7, 3))