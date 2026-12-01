# Day 03 연습 — 문제 설명은 README.md 를 보세요.
# 각 함수의 `pass`를 지우고 코드를 작성한 뒤, 이 파일을 실행하면 채점 결과가 나옵니다.


def sum_to_n(n):
    """1. 1부터 n까지의 합"""
    total = 0
    for i in range(n+1):
        total += i
    return total


def count_multiples(limit, k):
    """2. 1~limit 중 k의 배수 개수"""
    total = 0
    for i in range(1,limit +1,1):
        if i % k == 0:
            total += 1
    return total


def digit_sum(n):
    """3. 각 자리 숫자의 합 (while 사용)"""
    total =0
    while(n != 0):
        total += n %10
        n = n // 10
    return total


def fizzbuzz_list(n):
    """4. 1부터 n까지 FizzBuzz 결과를 담은 문자열 리스트"""
    ans = []
    if n == 0:
        return ans
    else:
        for i in range(1,n+1,1):
            if i % 3 == 0:
                if i % 5 == 0:
                    ans.append("FizzBuzz")
                else:
                    ans.append("Fizz")
            elif i % 5 == 0:
                ans.append("Buzz")
            else:
                ans.append(f"{i}")
        return ans


# ---------------- 채점 (아래는 고치지 않아도 됩니다) ----------------
CASES = [
    (
        "1. sum_to_n",
        sum_to_n,
        [((5,), 15), ((1,), 1), ((0,), 0), ((100,), 5050), ((10,), 55)],
    ),
    (
        "2. count_multiples",
        count_multiples,
        [
            ((10, 3), 3),
            ((10, 5), 2),
            ((4, 5), 0),
            ((30, 3), 10),
            ((1, 1), 1),
            ((10, 1), 10),
        ],
    ),
    (
        "3. digit_sum",
        digit_sum,
        [((1234,), 10), ((100,), 1), ((0,), 0), ((9,), 9), ((987654321,), 45)],
    ),
    (
        "4. fizzbuzz_list",
        fizzbuzz_list,
        [
            ((5,), ["1", "2", "Fizz", "4", "Buzz"]),
            ((1,), ["1"]),
            ((0,), []),
            (
                (15,),
                ["1", "2", "Fizz", "4", "Buzz", "Fizz", "7", "8", "Fizz", "Buzz",
                 "11", "Fizz", "13", "14", "FizzBuzz"],
            ),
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
