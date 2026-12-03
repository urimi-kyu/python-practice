# Day 06 연습 — 문제 설명은 README.md 를 보세요.
# 각 함수의 `pass`를 지우고 코드를 작성한 뒤, 이 파일을 실행하면 채점 결과가 나옵니다.


def count_over(nums, limit):
    """1. nums 중 limit보다 큰 값의 개수"""
    count = 0
    for i in nums:
        if i > limit:
            count += 1
    return count


def merge_sorted(a, b):
    """2. a와 b를 합쳐 오름차순으로 정렬한 새 리스트 (원본은 그대로)"""
    answer = a.copy()
    answer.extend(b)
    answer.sort()
    return answer


def row_sums(grid):
    """3. 2차원 리스트의 각 행의 합을 담은 리스트"""
    answer = []
    for row in grid:
        total = 0
        total = sum(row)
        answer += [total]
    return answer


def top_two(nums):
    """4. 서로 다른 값 중 큰 두 개 [가장 큰 값, 두 번째] (모자라면 있는 만큼)"""
    ex = []
    for i in nums:
        if i not in ex:
            ex.append(i)
    ex = sorted(ex, reverse=True)
    answer = []

    if len(ex) == 0:
        return answer
    elif len(ex) == 1:
        answer.append(ex[0])
        return answer
    else:
        for i in range(2):
            answer.append(ex[i])
        return answer

# ---------------- 채점 (아래는 고치지 않아도 됩니다) ----------------
CASES = [
    (
        "1. count_over",
        count_over,
        [
            (([3, 8, 5, 10], 5), 2),
            (([1, 2, 3], 3), 0),
            (([-1, 0, 1], -1), 2),
            (([4, 4, 4], 3), 3),
            (([], 0), 0),
        ],
    ),
    (
        "2. merge_sorted",
        merge_sorted,
        [
            (([3, 1], [2]), [1, 2, 3]),
            (([5, 5], [5]), [5, 5, 5]),
            (([9, 7], [8, 6]), [6, 7, 8, 9]),
            (([], [2, 1]), [1, 2]),
            (([], []), []),
        ],
    ),
    (
        "3. row_sums",
        row_sums,
        [
            (([[1, 2, 3], [4, 5, 6]],), [6, 15]),
            (([[10]],), [10]),
            (([[1, 2], [], [3]],), [3, 0, 3]),
            (([[-1, 1]],), [0]),
            (([],), []),
        ],
    ),
    (
        "4. top_two",
        top_two,
        [
            (([3, 1, 4, 1, 5],), [5, 4]),
            (([7, 7, 6],), [7, 6]),
            (([2, 9],), [9, 2]),
            (([5, 5],), [5]),
            (([-3, -1, -2],), [-1, -2]),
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
