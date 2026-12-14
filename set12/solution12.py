# 12세트: 2문제
# 문제 설명은 problems.md 를 보세요.
# 각 함수의 `pass`를 지우고 코드를 작성하면 됩니다.


def closest_to_zero(nums):
    """1. 0에 가장 가까운 수, 거리가 같으면 더 큰 수 (예: [-2, 2] -> 2)"""
    best = nums[0]
    for x in nums:
        if abs(x) < abs(best):
            best = x
        elif abs(x) == abs(best) and x > best:
            best = x
    return best


def rank_students(students):
    """2. 점수 높은 순, 같으면 이름 사전순으로 이름만 나열 (예: [("kim", 90), ("lee", 85), ("park", 90)] -> ["kim", "park", "lee"])"""
    answer = []
    students = sorted(students, key = lambda X:(-X[1],X[0]))
    for name,score in students:
        answer.append(name)
    return answer
        
