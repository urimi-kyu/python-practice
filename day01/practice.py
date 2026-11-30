# Day 01 연습 — 문제 설명은 README.md 를 보세요.
# 각 함수의 `pass`를 지우고 코드를 작성한 뒤, 이 파일을 실행하면 채점 결과가 나옵니다.


def swap(a, b):
    """1. 두 값의 순서를 바꾼 튜플 (b, a)"""
    A,B = a,b
    A,B = B,A
    return (B,A) 


def format_profile(name, age, city):
    """2. "이름: 민수 / 나이: 20세 / 도시: 서울" 모양의 문자열"""
    return print(f"이름:{name} / 나이:{age} / 도시:{city}")


def seconds_to_hms(seconds):
    """3. 초를 "H시간 M분 S초" 문자열로"""
    hour = seconds // 3600
    minutes = (seconds % 3600) // 60
    sec = seconds % 60
    return print(f"{hour}시간 {minutes}분 {sec}초")


def sum_of_line(line):
    """4. 공백으로 구분된 숫자 문자열의 합"""
    ex = map(int,line.split())
    sum = 0
    for i in ex:
        sum += i
    return print(sum)


# ---------------- 채점 (아래는 고치지 않아도 됩니다) ----------------
CASES = [
    ("1. swap", swap, [((1, 2), (2, 1)), (("x", "y"), ("y", "x")), ((5, 5), (5, 5))]),
    (
        "2. format_profile",
        format_profile,
        [
            (("민수", 20, "서울"), "이름: 민수 / 나이: 20세 / 도시: 서울"),
            (("Anna", 31, "Busan"), "이름: Anna / 나이: 31세 / 도시: Busan"),
        ],
    ),
    (
        "3. seconds_to_hms",
        seconds_to_hms,
        [
            ((3725,), "1시간 2분 5초"),
            ((59,), "0시간 0분 59초"),
            ((3600,), "1시간 0분 0초"),
            ((0,), "0시간 0분 0초"),
            ((86399,), "23시간 59분 59초"),
        ],
    ),
    (
        "4. sum_of_line",
        sum_of_line,
        [(("3 5 7",), 15), (("-2 10",), 8), (("",), 0), (("42",), 42), (("1  2   3",), 6)],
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
