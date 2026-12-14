# Day 15 연습 — 문제 설명은 README.md 를 보세요.
# 각 함수의 `pass`를 지우고 코드를 작성한 뒤, 이 파일을 실행하면 채점 결과가 나옵니다.


def factorial(n):
    """1. n! (0! = 1)"""
    if n <= 1:
        return 1
    else:
        return n * factorial(n-1)


def sum_digits(n):
    """2. 각 자리 숫자의 합 (재귀로)"""
    if n == 0:
        return 0
    else:
        return (n % 10) + sum_digits(n//10) 


def flatten(nested):
    """3. 중첩 리스트를 한 겹으로 펴기 (Day 12 복습)"""
    result = []
    for x in nested:
        if isinstance(x,list):
            result.extend(flatten(x))
        else:
            result.append(x)
    return result


def fib(n, memo=None):
    """4. n번째 피보나치 수, memo 로 기억하기 (Day 08·09 복습)"""
    if memo is None:
        memo = {}
    if n <2:
        return n
    if n in memo:
        return memo[n]
    memo[n] = fib(n-1,memo) + fib(n-2,memo)
    return memo[n]


# ---------------- 채점 (아래는 고치지 않아도 됩니다) ----------------
CASES = [
    (
        "1. factorial",
        factorial,
        [
            ((5,), 120),
            ((1,), 1),
            ((0,), 1),
            ((10,), 3628800),
        ],
    ),
    (
        "2. sum_digits",
        sum_digits,
        [
            ((123,), 6),
            ((9999,), 36),
            ((1000,), 1),
            ((7,), 7),
            ((0,), 0),
        ],
    ),
    (
        "3. flatten",
        flatten,
        [
            (([1, [2, [3, [4]]]],), [1, 2, 3, 4]),
            (([[1, 2], [3, [4, 5]], 6],), [1, 2, 3, 4, 5, 6]),
            (([1, 2, 3],), [1, 2, 3]),
            (([[], [[]]],), []),
            (([],), []),
        ],
    ),
    (
        "4. fib",
        fib,
        [
            ((0,), 0),
            ((1,), 1),
            ((2,), 1),
            ((10,), 55),
            ((30,), 832040),
            ((50,), 12586269025),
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
