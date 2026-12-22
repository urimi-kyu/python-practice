# 16세트: 2문제
# 문제 설명은 problems.md 를 보세요.
# 각 함수의 `pass`를 지우고 코드를 작성하면 됩니다.


def min_coins(amount):
    """1. 500/100/50/10원 동전으로 amount원을 거슬러 줄 때 최소 동전 개수 (예: 1260 -> 6)"""
    answer = 0
    k = [500,100,50,10]
    for money in k:
        answer += (amount // money)
        amount = (amount % money)
    return answer

def ox_score(result):
    """2. OX 퀴즈 점수: 연속으로 맞힌 개수만큼 점수, X는 0점 (예: "OOXOOOXO" -> 10)"""
    if result:
        answer = 0
        count = 0
        for ch in result:
                if ch == "O":
                    count += 1
                if ch == "X":
                    count = 0
                answer += count
        return answer
    else:
         return 0
