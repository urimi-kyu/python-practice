# Day 26 연습 — 문제 설명은 README.md 를 보세요.
# 각 함수의 `pass`를 지우고 코드를 작성한 뒤, 이 파일을 실행하면 채점 결과가 나옵니다.
from functools import wraps  # 1~3번에서 쓸 수 있어요


def shout(func):
    """1. 결과 문자열을 대문자로 바꾸고 끝에 '!' 를 붙이는 데코레이터 (원래 함수 이름은 유지)"""
    pass


def count_calls(func):
    """2. 호출할 때마다 wrapper.calls 가 1씩 늘어나는 데코레이터 (처음엔 0)"""
    pass


def repeat(times):
    """3. 함수를 times 번 실행해 결과들을 리스트로 돌려주는 데코레이터를 만드는 함수 (@repeat(3))"""
    pass


def top_n_longest(words, n):
    """4. 글자 수가 긴 순서(같으면 사전순)로 n 개를 리스트로 (Day 13 복습)"""
    pass


# ---------------- 채점 (아래는 고치지 않아도 됩니다) ----------------
# 데코레이터는 아래 도우미 함수가 직접 `@` 로 붙여 본 뒤, 결과를 비교해요.
def run_shout(name):
    @shout
    def greet(who):
        return f"hello {who}"

    return (greet(name), greet.__name__)


def run_count(add_times, sub_times):
    @count_calls
    def add(a, b):
        return a + b

    @count_calls
    def sub(a, b):
        return a - b

    results = [add(i, 1) for i in range(add_times)]
    results += [sub(i, 1) for i in range(sub_times)]
    return (results, add.calls, sub.calls)


def run_repeat(times, step):
    state = [0]

    def inc(s):
        state[0] += s
        return state[0]

    return repeat(times)(inc)(step)


CASES = [
    (
        "1. shout",
        run_shout,
        [
            (("kim",), ("HELLO KIM!", "greet")),
            (("",), ("HELLO !", "greet")),
            (("Py",), ("HELLO PY!", "greet")),
        ],
    ),
    (
        "2. count_calls",
        run_count,
        [
            ((3, 0), ([1, 2, 3], 3, 0)),
            ((2, 1), ([1, 2, -1], 2, 1)),
            ((0, 0), ([], 0, 0)),
            ((0, 2), ([-1, 0], 0, 2)),
        ],
    ),
    (
        "3. repeat",
        run_repeat,
        [
            ((3, 2), [2, 4, 6]),
            ((1, 5), [5]),
            ((0, 5), []),
            ((4, 1), [1, 2, 3, 4]),
        ],
    ),
    (
        "4. top_n_longest",
        top_n_longest,
        [
            ((["pear", "fig", "apple", "kiwi"], 2), ["apple", "kiwi"]),
            ((["b", "a", "cc"], 3), ["cc", "a", "b"]),
            ((["a", "b"], 0), []),
            ((["go", "py"], 5), ["go", "py"]),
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
