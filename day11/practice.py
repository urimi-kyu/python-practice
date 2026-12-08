# Day 11 연습 — 문제 설명은 README.md 를 보세요.
# 각 함수의 `pass`를 지우고 코드를 작성한 뒤, 이 파일을 실행하면 채점 결과가 나옵니다.


def squares_of_evens(nums):
    """1. 짝수만 골라 제곱한 리스트"""
    return [n**2 for n in nums if n % 2 == 0]


def word_lengths(words):
    """2. {단어: 글자 수} 딕셔너리"""
    return {word:len(word) for word in words}


def reverse_each(words):
    """3. 각 문자열을 뒤집은 새 리스트 (Day 10 복습)"""
    return [word[::-1] for word in words]


def flatten_odds(matrix):
    """4. 2차원 리스트를 펼치되 홀수만 담은 리스트"""
    return [col for row in matrix for col in row if col % 2 != 0]


# ---------------- 채점 (아래는 고치지 않아도 됩니다) ----------------
CASES = [
    (
        "1. squares_of_evens",
        squares_of_evens,
        [
            (([1, 2, 3, 4, 5, 6],), [4, 16, 36]),
            (([1, 3, 5],), []),
            (([-2, 0, 3],), [4, 0]),
            (([],), []),
        ],
    ),
    (
        "2. word_lengths",
        word_lengths,
        [
            ((["apple", "kiwi", "banana"],), {"apple": 5, "kiwi": 4, "banana": 6}),
            ((["a", "bb", "a"],), {"a": 1, "bb": 2}),
            ((["python"],), {"python": 6}),
            (([],), {}),
        ],
    ),
    (
        "3. reverse_each",
        reverse_each,
        [
            ((["abc", "hello"],), ["cba", "olleh"]),
            ((["level", "ab", "xyz"],), ["level", "ba", "zyx"]),
            ((["a", ""],), ["a", ""]),
            (([],), []),
        ],
    ),
    (
        "4. flatten_odds",
        flatten_odds,
        [
            (([[1, 2, 3], [4, 5], [6]],), [1, 3, 5]),
            (([[2, 4], [6]],), []),
            (([[], [7, 8, 9]],), [7, 9]),
            (([[-3, -2], [1]],), [-3, 1]),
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
