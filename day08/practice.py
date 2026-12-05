# Day 08 연습 — 문제 설명은 README.md 를 보세요.
# 각 함수의 `pass`를 지우고 코드를 작성한 뒤, 이 파일을 실행하면 채점 결과가 나옵니다.


def min_max(nums):
    """1. nums(숫자 1개 이상)의 (최솟값, 최댓값) 튜플"""
    return min(nums),max(nums)


def word_count(sentence):
    """2. 소문자로 바꾼 단어 → 나온 횟수 딕셔너리"""
    lower_sentence = sentence.lower().split()
    ans = {}
    for word in lower_sentence:
        if word not in ans:
            ans[word] = 0
        ans[word] += 1
    return ans


def common_items(a, b):
    """3. a와 b에 모두 있는 값을 중복 없이 오름차순 리스트로"""
    set_a = set(a)
    set_b = set(b)
    intersection = set_a & set_b
    ans = list(sorted(intersection))
    return ans


def group_by_length(words):
    """4. 글자 수 → 그 길이의 단어 리스트(나온 순서대로) 딕셔너리"""
    ans = {}
    for word in words:
        if len(word) not in ans:
            ans[len(word)] = []
        ans[len(word)].append(word)
    return ans


# ---------------- 채점 (아래는 고치지 않아도 됩니다) ----------------
CASES = [
    (
        "1. min_max",
        min_max,
        [(([3, 1, 4, 1, 5],), (1, 5)), (([7],), (7, 7)), (([-2, -9, 0],), (-9, 0)), (([2, 2],), (2, 2))],
    ),
    (
        "2. word_count",
        word_count,
        [
            (("the cat and The dog",), {"the": 2, "cat": 1, "and": 1, "dog": 1}),
            (("  Hi   hi ",), {"hi": 2}),
            (("",), {}),
            (("a b a b a",), {"a": 3, "b": 2}),
        ],
    ),
    (
        "3. common_items",
        common_items,
        [
            (([1, 2, 2, 3], [2, 3, 3, 4]), [2, 3]),
            (([5, 6], [7, 8]), []),
            (([], [1, 2]), []),
            ((["b", "a"], ["a", "c", "b"]), ["a", "b"]),
        ],
    ),
    (
        "4. group_by_length",
        group_by_length,
        [
            ((["a", "bb", "c", "dd", "eee"],), {1: ["a", "c"], 2: ["bb", "dd"], 3: ["eee"]}),
            ((["hi", "hi"],), {2: ["hi", "hi"]}),
            (([],), {}),
            ((["tree", "a", "bird", "cat"],), {4: ["tree", "bird"], 1: ["a"], 3: ["cat"]}),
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
