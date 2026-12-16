# Day 19 연습 — 문제 설명은 README.md 를 보세요.
# 각 함수의 `pass`를 지우고 코드를 작성한 뒤, 이 파일을 실행하면 채점 결과가 나옵니다.


def square_all(nums):
    """1. 각 값을 제곱한 새 리스트 (map + lambda)"""
    if nums: return list(map(lambda X : X ** 2,nums))
    else:
        return []

def keep_long(words, n):
    """2. 길이가 n 이상인 단어만 남긴 리스트 (filter + lambda)"""
    return list(filter(lambda X : len(X) >= n,words))


def make_scoreboard(names, scores):
    """3. {이름: 점수} 딕셔너리 (길이가 다르면 짧은 쪽에 맞춤)"""
    return dict(zip(names,scores))


def rank_names(names, scores):
    """4. 점수 높은 순(같으면 이름 가나다순)으로 이름만 담은 리스트"""
    ex_dict = dict(zip(names,scores))
    return sorted(ex_dict,key = lambda X: (-ex_dict.get(X) , X))

# ---------------- 채점 (아래는 고치지 않아도 됩니다) ----------------
CASES = [
    (
        "1. square_all",
        square_all,
        [
            (([1, 2, 3],), [1, 4, 9]),
            (([-2, 0, 5],), [4, 0, 25]),
            (([],), []),
        ],
    ),
    (
        "2. keep_long",
        keep_long,
        [
            ((["apple", "fig", "banana", "kiwi"], 5), ["apple", "banana"]),
            ((["apple", "fig", "banana", "kiwi"], 4), ["apple", "banana", "kiwi"]),
            ((["a", "bb"], 3), []),
            (([], 1), []),
        ],
    ),
    (
        "3. make_scoreboard",
        make_scoreboard,
        [
            ((["철수", "영희"], [80, 95]), {"철수": 80, "영희": 95}),
            ((["철수", "영희", "민수"], [80, 95]), {"철수": 80, "영희": 95}),
            (([], []), {}),
        ],
    ),
    (
        "4. rank_names",
        rank_names,
        [
            ((["철수", "영희", "민수"], [80, 95, 70]), ["영희", "철수", "민수"]),
            ((["하나", "가을", "나래"], [90, 90, 100]), ["나래", "가을", "하나"]),
            ((["솔"], [50]), ["솔"]),
            (([], []), []),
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
