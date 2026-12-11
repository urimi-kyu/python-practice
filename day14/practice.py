# Day 14 연습 — 문제 설명은 README.md 를 보세요.
# 각 함수의 `pass`를 지우고 코드를 작성한 뒤, 이 파일을 실행하면 채점 결과가 나옵니다.


def split_even_odd(nums):
    """1. (짝수 리스트, 홀수 리스트) 튜플 (Day 08·11 복습)"""
    even = []
    odd = []
    for i in nums:
        if i % 2 == 0:
            even.append(i)
        else:
            odd.append(i)
    return even,odd


def top_scores(scores, n=3):
    """2. 큰 순서로 n개 (기본 3개)"""
    score_sort = sorted(scores,reverse=True)
    if len(score_sort) > n:
        return [score_sort[i] for i in range(n)]
    else:
        return score_sort


def group_by_initial(words):
    """3. 첫 글자별로 묶기, 각 리스트는 사전순 (Day 12·13 복습)"""
    answer = {}
    for word in words:
        if word[0] not in answer:
            answer[word[0]] = [word]
        else:
            answer[word[0]].append(word)
    return answer


def popular_tags(items, min_count=2):
    """4. min_count개 이상의 상품에 붙은 태그, 많은 순(같으면 사전순)"""
    ex = {}
    Q={}
    for item in items:
        A = set(item["tags"])
        for  k in A:
                ex[k] = ex.get(k,0) + 1
    for tag in ex:
        if ex[tag] >= min_count:
            Q[tag] = ex[tag]
    answer = sorted(Q,key = lambda X: (-Q[X],X))
    return answer


# ---------------- 채점 (아래는 고치지 않아도 됩니다) ----------------
ITEMS = [
    {"name": "A", "tags": ["red", "big"]},
    {"name": "B", "tags": ["red", "small"]},
    {"name": "C", "tags": ["big", "red", "red"]},
]

CASES = [
    (
        "1. split_even_odd",
        split_even_odd,
        [
            (([1, 2, 3, 4, 5],), ([2, 4], [1, 3, 5])),
            (([2, 4],), ([2, 4], [])),
            (([-1, 0],), ([0], [-1])),
            (([],), ([], [])),
        ],
    ),
    (
        "2. top_scores",
        top_scores,
        [
            (([5, 1, 9, 7],), [9, 7, 5]),
            (([5, 1, 9, 7], 2), [9, 7]),
            (([5, 5, 5, 5],), [5, 5, 5]),
            (([3, 1],), [3, 1]),
            (([],), []),
        ],
    ),
    (
        "3. group_by_initial",
        group_by_initial,
        [
            ((["banana", "apple", "avocado"],), {"b": ["banana"], "a": ["apple", "avocado"]}),
            ((["b", "a", "b"],), {"b": ["b", "b"], "a": ["a"]}),
            ((["kiwi"],), {"k": ["kiwi"]}),
            (([],), {}),
        ],
    ),
    (
        "4. popular_tags",
        popular_tags,
        [
            ((ITEMS,), ["red", "big"]),
            ((ITEMS, 3), ["red"]),
            ((ITEMS, 1), ["red", "big", "small"]),
            (([{"name": "X", "tags": ["b", "a"]}], 1), ["a", "b"]),
            (([], 1), []),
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
