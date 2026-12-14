# 13세트: 2문제
# 문제 설명은 problems.md 를 보세요.
# 각 함수의 `pass`를 지우고 코드를 작성하면 됩니다.


def remove_pairs(s):
    """1. 바로 옆에 붙은 같은 글자 두 개를 계속 지운 결과 (예: "abba" -> "", "aabbc" -> "c")"""
    answer = []
    curr = ""
    for ch in s:
        if answer and curr == ch:
            answer.pop()
            if answer:
                curr = answer[-1]
            else:
                curr = ""
        else:
            curr = ch
            answer.append(ch)
    return "".join(answer)


def queue_ops(commands):
    """2. "push 숫자"/"pop" 명령을 큐로 처리하고 pop한 값들을 리스트로 (예: ["push 1", "pop", "pop"] -> [1, -1])"""
    answer = []
    result = []
    for s in commands:
        ex = s.split()
        if ex[0] == "push":
            result.append(int(ex[1]))
        else:
            if result:
                answer.append(result.pop(0))
            else:
                answer.append(-1)
    return answer
