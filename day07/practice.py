# Day 07 연습 — 문제 설명은 README.md 를 보세요.
# 각 함수의 `pass`를 지우고 코드를 작성한 뒤, 이 파일을 실행하면 채점 결과가 나옵니다.


def fizzbuzz_list(n):
    """1. 1부터 n까지, 15의 배수는 "FizzBuzz", 3의 배수는 "Fizz", 5의 배수는 "Buzz", 나머지는 숫자 그대로"""
    answer = []
    for i in range(1,n+1):
        if i % 3 == 0:
            if i % 5 == 0:
                answer.append("FizzBuzz")
            else:
                answer.append("Fizz")
        elif i % 5 == 0:
            answer.append("Buzz")
        else:
            answer.append(i)
    return answer
        



def count_vowels(text):
    """2. text 안의 모음(a, e, i, o, u) 개수 (대소문자 구분 없이)"""
    answer = 0
    text = text.lower()
    for ch in text:
        if ch in "aeiou":
            answer += 1
    return answer


def unique_words(sentence):
    """3. 소문자로 바꾼 단어들을 중복 없이 사전순으로 정렬한 리스트"""
    A = sentence.lower().split()
    ex = []
    for i in A:
        if i not in ex:
            ex.append(i)
    ex.sort()
    return ex



def transpose(grid):
    if len(grid) == 0:
        return []
    result = []
    for c in range(len(grid[0])):
        new_row = []
        for row in grid:
            new_row.append(row[c])
        result.append(new_row)
    return result


# ---------------- 채점 (아래는 고치지 않아도 됩니다) ----------------
CASES = [
    (
        "1. fizzbuzz_list",
        fizzbuzz_list,
        [
            ((5,), [1, 2, "Fizz", 4, "Buzz"]),
            ((3,), [1, 2, "Fizz"]),
            ((1,), [1]),
            ((15,), [1, 2, "Fizz", 4, "Buzz", "Fizz", 7, 8, "Fizz", "Buzz", 11, "Fizz", 13, 14, "FizzBuzz"]),
            ((0,), []),
        ],
    ),
    (
        "2. count_vowels",
        count_vowels,
        [
            (("Hello World",), 3),
            (("AEIOU",), 5),
            (("Python is fun",), 3),
            (("rhythm",), 0),
            (("",), 0),
        ],
    ),
    (
        "3. unique_words",
        unique_words,
        [
            (("the cat and The dog",), ["and", "cat", "dog", "the"]),
            (("b a b",), ["a", "b"]),
            (("  Hi   hi ",), ["hi"]),
            (("one",), ["one"]),
            (("",), []),
        ],
    ),
    (
        "4. transpose",
        transpose,
        [
            (([[1, 2, 3], [4, 5, 6]],), [[1, 4], [2, 5], [3, 6]]),
            (([[1, 2]],), [[1], [2]]),
            (([[1], [2], [3]],), [[1, 2, 3]]),
            (([[7]],), [[7]]),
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
