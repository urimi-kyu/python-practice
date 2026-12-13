# 13세트 모범 답안 (다 풀고 나서 확인하세요)


def remove_pairs(s):
    st = []
    for ch in s:
        if st and st[-1] == ch:
            st.pop()
        else:
            st.append(ch)
    return "".join(st)


def queue_ops(commands):
    q = []
    result = []
    for cmd in commands:
        parts = cmd.split()
        if parts[0] == "push":
            q.append(int(parts[1]))
        else:
            if q:
                result.append(q.pop(0))
            else:
                result.append(-1)
    return result
