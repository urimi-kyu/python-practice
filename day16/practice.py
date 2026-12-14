# Day 16 연습 — 문제 설명은 README.md 를 보세요.
# 각 함수의 `pass`를 지우고 코드를 작성한 뒤, 이 파일을 실행하면 채점 결과가 나옵니다.


def validate_age(text):
    """(이미 만들어져 있어요) 올바른 나이면 정수로, 아니면 ValueError 를 일으킵니다."""
    try:
        age = int(text)
    except ValueError:
        raise ValueError("숫자가 아니에요")
    if age < 0 or age > 150:
        raise ValueError("나이는 0~150 사이여야 해요")
    return age


def safe_int(text, default=0):
    """1. 정수로 바꾸되 실패하면 default"""
    try:
        answer = int(text)
    except:
        answer = default
    return answer


def safe_divide(a, b):
    """2. a / b, 계산할 수 없으면 None"""
    try:
        answer = a/b
    except:
        return None
    else:
        return answer


def age_message(text):
    """3. validate_age 를 불러 '20살' 또는 '오류: 메시지' 돌려주기"""
    try:
        age = validate_age(text)
    except ValueError as e:
        return f"오류: {e}"
    else:
        return f"{age}살"



def sum_valid(nested):
    """4. 중첩 리스트에서 숫자(또는 숫자 문자열)만 더하기 (Day 15 복습)"""
    total = 0
    for x in nested:
        if isinstance(x,list):
            total += sum_valid(x)
        elif isinstance(x,(int,float)):
            total += x
        else:
            try:
                total += int(x)
            except:
                pass
    return total



# ---------------- 채점 (아래는 고치지 않아도 됩니다) ----------------
CASES = [
    (
        "1. safe_int",
        safe_int,
        [
            (("42",), 42),
            ((" 7 ",), 7),
            (("-5",), -5),
            (("abc",), 0),
            (("3.5",), 0),
            (("", -1), -1),
        ],
    ),
    (
        "2. safe_divide",
        safe_divide,
        [
            ((10, 2), 5.0),
            ((7, 2), 3.5),
            ((0, 5), 0.0),
            ((1, 0), None),
            ((10, "a"), None),
        ],
    ),
    (
        "3. age_message",
        age_message,
        [
            (("20",), "20살"),
            ((" 7 ",), "7살"),
            (("abc",), "오류: 숫자가 아니에요"),
            (("-3",), "오류: 나이는 0~150 사이여야 해요"),
            (("200",), "오류: 나이는 0~150 사이여야 해요"),
        ],
    ),
    (
        "4. sum_valid",
        sum_valid,
        [
            (([1, "2", ["x", 3, ["4"]]],), 10),
            (([[1.5, "2"], "3"],), 6.5),
            ((["a", None, ["b"]],), 0),
            (([" 8 ", "9.5", [[]]],), 8),
            (([],), 0),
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
