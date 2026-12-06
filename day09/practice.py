# Day 09 연습 — 문제 설명은 README.md 를 보세요.
# 각 함수의 `pass`를 지우고 코드를 작성한 뒤, 이 파일을 실행하면 채점 결과가 나옵니다.


def greet(name, greeting="안녕하세요"):
    """1. "인사말, 이름님!" 문자열 (greeting 기본값은 "안녕하세요")"""
    return f"{greeting}, {name}님!"


def most_frequent(nums):
    """2. 가장 많이 나온 값 (횟수가 같으면 더 작은 값)"""
    ex = {}
    for num in nums:
        if num not in ex:
            ex[num] = 0
        ex[num] += 1
    A = sorted(ex)
    return max(ex, key = ex.get)


def describe(nums):
    """3. (개수, 합, 평균) 튜플 — 평균은 소수 둘째 자리 반올림, 빈 리스트는 (0, 0, 0.0)"""
   
    if nums:
            K = len(nums)
            total = sum(nums)
            avg = total / K
            return K, total, round(avg,2)
    else:
        return 0, 0, 0.0
    


def clamp_all(nums, low=0, high=100):
    """4. 각 값을 low~high 범위로 맞춘 새 리스트"""
    answer = []
    for i in nums:
        if i < low:
            answer.append(low)
        elif i > high:
            answer.append(high)
        else:
            answer.append(i)
    return answer


# ---------------- 채점 (아래는 고치지 않아도 됩니다) ----------------
CASES = [
    (
        "1. greet",
        greet,
        [
            (("민수",), "안녕하세요, 민수님!"),
            (("지아", "반가워요"), "반가워요, 지아님!"),
            (("Tom", "Hi"), "Hi, Tom님!"),
            (("하준",), "안녕하세요, 하준님!"),
        ],
    ),
    (
        "2. most_frequent",
        most_frequent,
        [
            (([1, 2, 2, 3, 3],), 2),
            (([5],), 5),
            (([4, 4, 1, 1, 1],), 1),
            (([7, 7, 8, 8, 8, 7],), 7),
        ],
    ),
    (
        "3. describe",
        describe,
        [
            (([1, 2, 4],), (3, 7, 2.33)),
            (([10],), (1, 10, 10.0)),
            (([1, 2],), (2, 3, 1.5)),
            (([],), (0, 0, 0.0)),
        ],
    ),
    (
        "4. clamp_all",
        clamp_all,
        [
            (([-5, 50, 120],), [0, 50, 100]),
            (([1, 9, 15], 2, 10), [2, 9, 10]),
            (([-3, 4, 200], -1, 5), [-1, 4, 5]),
            (([],), []),
        ],
    ),
]


def run():
    passed_all = 0
    for title, func, cases in CASES:
        failures = []
        for args, expected in cases:
            try:
                got = func(*args)
            except Exception as error:  # 오류가 나도 다음 문제를 계속 채점
                got = f"오류: {error!r}"
            if got != expected:
                failures.append((args, expected, got))
        if failures:
            print(f"❌ {title}")
            for args, expected, got in failures:
                print(f"    입력 {args} → 기대 {expected!r}, 결과 {got!r}")
        else:
            print(f"✅ {title}")
            passed_all += 1
    print(f"\n{passed_all}/{len(CASES)} 문제 통과")


if __name__ == "__main__":
    run()
