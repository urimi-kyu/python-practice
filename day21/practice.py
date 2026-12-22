# Day 21 연습 — 문제 설명은 README.md 를 보세요.
# 각 함수의 `pass`를 지우고 코드를 작성한 뒤, 이 파일을 실행하면 채점 결과가 나옵니다.
import os
import tempfile


def power(base, exp):
    """1. base 의 exp 제곱을 재귀로 계산 (** 연산자 금지)"""
    if exp == 0:
        return 1
    else:
        return base * power(base,exp-1)


def parse_scores(text):
    """2. 공백으로 나눈 조각 중 정수로 바꿀 수 있는 것만 정수 리스트로"""
    answer = []
    for word in text.split():
        try:
            answer.append(int(word))
        except:
            pass
    return answer


def top_words(path, n):
    """3. 파일에서 많이 나온 단어 n개를 (단어, 횟수) 리스트로 (동률이면 단어순, 파일 없으면 [])"""
    


def rank_students(path):
    """4. '이름,점수' 파일을 점수 높은 순 '1등 이름 점수점' 리스트로 (잘못된 줄은 건너뜀, 파일 없으면 [])"""
    pass


# ---------------- 채점 (아래는 고치지 않아도 됩니다) ----------------
# 채점할 때 임시 폴더에 아래 파일들을 만들어 그 안에서 실행해요.
FILES = {
    "words.txt": "b a b\nc a b\n",
    "ties.txt": "x y z y x",
    "case.txt": "Apple apple",
    "empty.txt": "",
    "scores.txt": "철수,80\n영희,95\n민수,abc\n\n지수,95\n솔\n하나,70\n",
    "one.txt": "a,1\n",
}

CASES = [
    (
        "1. power",
        power,
        [
            ((2, 10), 1024),
            ((5, 0), 1),
            ((3, 1), 3),
            ((7, 2), 49),
        ],
    ),
    (
        "2. parse_scores",
        parse_scores,
        [
            (("80 abc 95",), [80, 95]),
            (("1 2.5 3",), [1, 3]),
            (("  7   8 ",), [7, 8]),
            (("",), []),
        ],
    ),
    (
        "3. top_words",
        top_words,
        [
            (("words.txt", 2), [("b", 3), ("a", 2)]),
            (("ties.txt", 3), [("x", 2), ("y", 2), ("z", 1)]),
            (("case.txt", 5), [("apple", 2)]),
            (("empty.txt", 3), []),
            (("없는파일.txt", 3), []),
        ],
    ),
    (
        "4. rank_students",
        rank_students,
        [
            (("scores.txt",), ["1등 영희 95점", "2등 지수 95점", "3등 철수 80점", "4등 하나 70점"]),
            (("one.txt",), ["1등 a 1점"]),
            (("empty.txt",), []),
            (("없는파일.txt",), []),
        ],
    ),
]


def run():
    passed_all = 0
    old_dir = os.getcwd()
    with tempfile.TemporaryDirectory() as tmp:
        for name, text in FILES.items():
            with open(os.path.join(tmp, name), "w", encoding="utf-8") as f:
                f.write(text)
        os.chdir(tmp)
        try:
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
        finally:
            os.chdir(old_dir)
    print(f"\n{passed_all}/{len(CASES)} 문제 통과")


if __name__ == "__main__":
    run()
