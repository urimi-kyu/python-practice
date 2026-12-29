# 코테 문법 Day 06 연습 — 문제 설명은 README.md 를 보세요.
# 각 함수의 `pass`를 지우고 코드를 작성한 뒤, 이 파일을 실행하면 채점 결과가 나옵니다.


def top_k(nums, k):
    """1. 큰 수부터 k개를 큰 순서대로 담은 새 리스트 (k가 길이보다 크면 전부)"""
    return sorted(nums,reverse=True)[:k]


def sort_players(players):
    """2. (이름, 점수) 리스트를 점수 내림차순, 점수가 같으면 이름이 사전순으로 뒤인 사람 먼저 정렬한 새 리스트"""
    return sorted(players,key = lambda X:(X[1],X[0]),reverse= True)


def competition_rank(scores):
    """3. 입력 순서 그대로 각 점수의 등수 리스트 (동점은 같은 등수, 다음 등수는 인원수만큼 건너뜀)"""
    result = sorted(scores,reverse=True)
    answer = {}
    for idx,score in enumerate(result,1):
        if score not in answer:
            answer[score] = idx
    dap = []
    for score in scores:
        dap.append(answer[score])
    return dap


def word_list(text):
    """4. 영어 소문자로만 된 단어를 중복 없이, 긴 단어 먼저 / 같으면 사전순으로 정렬한 리스트 (Day 01·04·05 복습)"""
    A = set()
    for word in text.split():
        if all('a'<=ch<='z' for ch in word):
            A.add(word)
    return sorted(A,key = lambda X: (-len(X),X))


# ---------------- 채점 (아래는 고치지 않아도 됩니다) ----------------
CASES = [
    (
        "1. top_k",
        top_k,
        [
            (([5, 1, 9, 3], 2), [9, 5]),
            (([4, 4, 1], 2), [4, 4]),
            (([1, 2], 5), [2, 1]),
            (([-1, -5, -3], 1), [-1]),
            (([], 3), []),
            (([7, 8], 0), []),
        ],
    ),
    (
        "2. sort_players",
        sort_players,
        [
            (([("bob", 90), ("amy", 90), ("cat", 80)],), [("bob", 90), ("amy", 90), ("cat", 80)]),
            (([("a", 1), ("b", 2)],), [("b", 2), ("a", 1)]),
            (([("kim", 70), ("lee", 70), ("park", 70)],), [("park", 70), ("lee", 70), ("kim", 70)]),
            (([],), []),
            (([("x", 50), ("y", 60), ("z", 50), ("w", 60)],), [("y", 60), ("w", 60), ("z", 50), ("x", 50)]),
        ],
    ),
    (
        "3. competition_rank",
        competition_rank,
        [
            (([90, 80, 90, 70],), [1, 3, 1, 4]),
            (([70, 90, 80, 90, 60],), [4, 1, 3, 1, 5]),
            (([5, 5, 5],), [1, 1, 1]),
            (([1, 2, 3],), [3, 2, 1]),
            (([],), []),
            (([100],), [1]),
        ],
    ),
    (
        "4. word_list",
        word_list,
        [
            (("the cat the Dog 고양이 a cat is",), ["cat", "the", "is", "a"]),
            (("apple bob apple cat",), ["apple", "bob", "cat"]),
            (("a1 b2 ab",), ["ab"]),
            (("Hello World",), []),
            (("",), []),
            (("zz aa zz",), ["aa", "zz"]),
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
