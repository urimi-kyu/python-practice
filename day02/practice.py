# Day 02 연습 — 문제 설명은 README.md 를 보세요.
# 각 함수의 `pass`를 지우고 코드를 작성한 뒤, 이 파일을 실행하면 채점 결과가 나옵니다.


def grade(score):
    """1. 점수를 등급 문자열("A"~"F")로"""
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"



def is_leap_year(year):
    """2. 윤년이면 True, 아니면 False"""
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0 )


def fizzbuzz(n):
    """3. "FizzBuzz" / "Fizz" / "Buzz" / 숫자 문자열"""
    if n % 3 == 0:
                if n % 5 == 0:
                    return "FizzBuzz"
                else:
                    return "Fizz"
    elif n % 5 == 0:
        return "Buzz"
    else:
        return str(n)
    
    
    


def time_label(seconds):
    """4. 초를 "S초" / "M분 S초" / "H시간 M분 S초"로 (음수·0은 따로 처리)"""
    if seconds < 0:
        return "잘못된 입력"
    elif seconds == 0:
        return "없음"
    elif seconds < 60:
        return f"{seconds}초"
    elif seconds < 3600:
        return f"{seconds//60}분 {(seconds % 60)}초"
    else:
        return f"{seconds//3600}시간 {(seconds%3600)//60}분 {(seconds % 3600) % 60}초"

# ---------------- 채점 (아래는 고치지 않아도 됩니다) ----------------
CASES = [
    (
        "1. grade",
        grade,
        [
            ((100,), "A"),
            ((95,), "A"),
            ((90,), "A"),
            ((89,), "B"),
            ((80,), "B"),
            ((79,), "C"),
            ((70,), "C"),
            ((65,), "D"),
            ((60,), "D"),
            ((59,), "F"),
            ((0,), "F"),
        ],
    ),
    (
        "2. is_leap_year",
        is_leap_year,
        [
            ((2024,), True),
            ((2023,), False),
            ((1900,), False),
            ((2000,), True),
            ((2100,), False),
            ((2400,), True),
            ((4,), True),
        ],
    ),
    (
        "3. fizzbuzz",
        fizzbuzz,
        [
            ((15,), "FizzBuzz"),
            ((30,), "FizzBuzz"),
            ((9,), "Fizz"),
            ((10,), "Buzz"),
            ((7,), "7"),
            ((1,), "1"),
        ],
    ),
    (
        "4. time_label",
        time_label,
        [
            ((-1,), "잘못된 입력"),
            ((0,), "없음"),
            ((45,), "45초"),
            ((59,), "59초"),
            ((60,), "1분 0초"),
            ((125,), "2분 5초"),
            ((3599,), "59분 59초"),
            ((3600,), "1시간 0분 0초"),
            ((3725,), "1시간 2분 5초"),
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
