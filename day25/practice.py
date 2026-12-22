# Day 25 연습 — 문제 설명은 README.md 를 보세요.
# 각 함수의 `pass`를 지우고 코드를 작성한 뒤, 이 파일을 실행하면 채점 결과가 나옵니다.


def countdown(n):
    """1. n 부터 1 까지 하나씩 yield 하는 제너레이터 (n 이 0 이하면 아무것도 내보내지 않음)"""
    for i in range(n,0,-1):
        yield i


def fibonacci(n):
    """2. 피보나치 수열(0, 1, 1, 2, ...)의 처음 n 개를 하나씩 yield 하는 제너레이터"""
    a= 0
    b = 1
    for _ in range(n):
        yield a
        a,b = b,(a+b)


def chunks(items, size):
    """3. 리스트 items 를 size 개씩 잘라 리스트 조각을 차례로 yield 하는 제너레이터"""
    for i in range(0,len(items),size):
        yield items[i:i+size]


def long_words_upper(words, n):
    """4. 길이가 n 이상인 단어를 대문자로 바꾼 리스트와 그 글자 수 합계를 (리스트, 합계) 로 (Day 11 복습)"""
    upper = [w.upper() for w in words if len(w) >= n]
    B = sum(len(w) for w in upper)
    return upper,B


# ---------------- 채점 (아래는 고치지 않아도 됩니다) ----------------
# 제너레이터는 아래 도우미 함수가 list() 로 꺼내 본 뒤, 결과를 비교해요.
def run_countdown(n):
    gen = countdown(n)
    first = next(gen, None)  # 제너레이터라면 next() 로 하나씩 꺼낼 수 있어요
    return (first, list(countdown(n)))


def run_gen(func, *args):
    return list(func(*args))


CASES = [
    (
        "1. countdown",
        run_countdown,
        [
            ((5,), (5, [5, 4, 3, 2, 1])),
            ((1,), (1, [1])),
            ((0,), (None, [])),
            ((-2,), (None, [])),
        ],
    ),
    (
        "2. fibonacci",
        lambda n: run_gen(fibonacci, n),
        [
            ((7,), [0, 1, 1, 2, 3, 5, 8]),
            ((1,), [0]),
            ((0,), []),
            ((10,), [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]),
        ],
    ),
    (
        "3. chunks",
        lambda items, size: run_gen(chunks, items, size),
        [
            (([1, 2, 3, 4, 5], 2), [[1, 2], [3, 4], [5]]),
            (([1, 2, 3], 3), [[1, 2, 3]]),
            (([1, 2, 3], 5), [[1, 2, 3]]),
            (([], 3), []),
        ],
    ),
    (
        "4. long_words_upper",
        long_words_upper,
        [
            ((["apple", "fig", "kiwi", "go"], 4), (["APPLE", "KIWI"], 9)),
            ((["python", "code", "is", "fun"], 3), (["PYTHON", "CODE", "FUN"], 13)),
            ((["a", "bb"], 3), ([], 0)),
            (([], 1), ([], 0)),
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
