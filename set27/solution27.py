# 27세트: 2문제
# 문제 설명은 problems.md 를 보세요.
# 각 함수의 `pass`를 지우고 코드를 작성하면 됩니다.
from collections import Counter


def statistics(nums):
    """1. 홀수 개의 정수에서 [산술평균(반올림), 중앙값, 최빈값(여러 개면 두 번째로 작은 값), 범위] 구하기
    (예: [1, 3, 8, -2, 2] -> [2, 2, 1, 10])"""
    cnt = Counter(nums)
    avg = round(sum(nums) / len(nums))
    mid = sorted(nums)[(len(nums)//2)]
    ran = max(nums) - min(nums)
    most = max(cnt.values())
    result = []
    for item,values in cnt.items():
        if values == most:
            result.append(item)
    result.sort()
    if len(result) != 1:
        an = result[1]
    else:
        an = result[0]
    return [avg,mid,an,ran]



def top_players(records, m, k):
    """2. "이름 점수" 기록들에서 m번 미만 기록한 사람을 빼고, 최고 점수 높은 순(같으면 이름 사전순 뒤가 먼저)으로 최대 k명을 "이름:점수"로 돌려주기
    (예: ["amy 50", "bob 70", "amy 80", "cat 80", "bob 20"], 2, 5 -> ["amy:80", "bob:70"])"""
    info = {}
    for line in records:
        name,score = line.split()
        if name not in info:
            info[name] = [0,0]
        if info[name][0]<int(score):
            info[name][0] = int(score)
        info[name][1] += 1
    result = {}
    for name, an in info.items():
        if an[1] >= m:
            result[name] = an[0]
    result = sorted(result.items(),key = lambda X: (X[1],X[0]),reverse= True)[:k]
    return ["%s:%d" % (name, score) for name, score in result]


