# Day 13 연습 — 문제 설명은 README.md 를 보세요.
# 각 함수의 `pass`를 지우고 코드를 작성한 뒤, 이 파일을 실행하면 채점 결과가 나옵니다.


def sort_desc(nums):
    """1. 큰 수부터 정렬한 새 리스트"""
    return sorted(nums,reverse= True)


def sort_by_length(words):
    """2. 글자 수가 짧은 순 (같으면 원래 순서 유지)"""
    return sorted(words,key = len)


def rank_names(students):
    """3. 점수 높은 순, 같으면 이름 순으로 이름만 리스트로 (Day 12 복습)"""
    students_sorted = sorted(students,key = lambda s:(-s["score"],s["name"]))
    return [student["name"] for student in students_sorted]


def top_words(text, n):
    """4. 많이 나온 단어 순(같으면 사전순) n개"""
    ex = text.split()
    ex_dict = {}
    for word in ex:
        ex_dict[word] = ex_dict.get("word",0) + 1
    return sorted(ex_dict,key = lambda w: (-ex_dict[w],w))[:n]


# ---------------- 채점 (아래는 고치지 않아도 됩니다) ----------------
CASES = [
    (
        "1. sort_desc",
        sort_desc,
        [
            (([3, 1, 2],), [3, 2, 1]),
            (([5, 5, 1],), [5, 5, 1]),
            (([-1, -5, 0],), [0, -1, -5]),
            (([],), []),
        ],
    ),
    (
        "2. sort_by_length",
        sort_by_length,
        [
            ((["apple", "fig", "kiwi", "a"],), ["a", "fig", "kiwi", "apple"]),
            ((["bb", "aa", "c"],), ["c", "bb", "aa"]),
            ((["ccc", "bb", "aaa"],), ["bb", "ccc", "aaa"]),
            (([],), []),
        ],
    ),
    (
        "3. rank_names",
        rank_names,
        [
            (([{"name": "민수", "score": 80}, {"name": "지연", "score": 95}, {"name": "철수", "score": 80}],), ["지연", "민수", "철수"]),
            (([{"name": "b", "score": 1}, {"name": "a", "score": 1}],), ["a", "b"]),
            (([{"name": "민수", "score": 70}],), ["민수"]),
            (([],), []),
        ],
    ),
    (
        "4. top_words",
        top_words,
        [
            (("a b a c b a", 2), ["a", "b"]),
            (("x y z", 2), ["x", "y"]),
            (("b a b a", 1), ["a"]),
            (("a a b", 5), ["a", "b"]),
            (("", 3), []),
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
