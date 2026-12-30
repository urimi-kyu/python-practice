# 코테 문법 Day 09 연습 — 문제 설명은 README.md 를 보세요.
# 각 함수의 `pass`를 지우고 코드를 작성한 뒤, 이 파일을 실행하면 채점 결과가 나옵니다.


def transpose(grid):
    """1. grid의 행과 열을 바꾼 새 격자 (리스트의 리스트)"""
    pass


def rotate_cw(grid):
    """2. grid를 시계 방향으로 90도 돌린 새 격자 (원본은 바뀌면 안 됨)"""
    pass


def shift_right(arr, k):
    """3. arr를 오른쪽으로 k칸 원형으로 민 새 리스트 (k는 0·음수·아주 큰 수 가능, 빈 리스트는 [])"""
    pass


def rotate_then_count(grid, k, r, c):
    """4. grid를 시계 방향 90도씩 k번 돌린 뒤, (r, c)의 상하좌우 이웃 중 1의 개수 (Day 08 복습)"""
    pass


# ---------------- 채점 (아래는 고치지 않아도 됩니다) ----------------
def _rotate_then_check(grid):
    before = [r[:] for r in grid]
    result = rotate_cw(grid)
    return result if grid == before else "원본 격자를 바꿨어요"


def _count_then_check(grid, k, r, c):
    before = [row[:] for row in grid]
    result = rotate_then_count(grid, k, r, c)
    return result if grid == before else "원본 격자를 바꿨어요"


G = [[1, 1, 1], [0, 0, 0], [0, 0, 0]]

CASES = [
    (
        "1. transpose",
        transpose,
        [
            (([[1, 2, 3], [4, 5, 6]],), [[1, 4], [2, 5], [3, 6]]),
            (([[1, 2], [3, 4]],), [[1, 3], [2, 4]]),
            (([[7, 8, 9]],), [[7], [8], [9]]),
            (([[5]],), [[5]]),
        ],
    ),
    (
        "2. rotate_cw",
        _rotate_then_check,
        [
            (([[1, 2], [3, 4]],), [[3, 1], [4, 2]]),
            (([[1, 2], [3, 4], [5, 6]],), [[5, 3, 1], [6, 4, 2]]),
            (([[1, 2, 3]],), [[1], [2], [3]]),
            (([[9]],), [[9]]),
        ],
    ),
    (
        "3. shift_right",
        shift_right,
        [
            (([1, 2, 3, 4, 5], 2), [4, 5, 1, 2, 3]),
            (([1, 2, 3, 4, 5], 0), [1, 2, 3, 4, 5]),
            (([1, 2, 3, 4, 5], 7), [4, 5, 1, 2, 3]),
            (([1, 2, 3, 4, 5], -1), [2, 3, 4, 5, 1]),
            (([1, 2, 3], 1000000000), [3, 1, 2]),
            (([], 3), []),
        ],
    ),
    (
        "4. rotate_then_count",
        _count_then_check,
        [
            ((G, 1, 1, 2), 2),
            ((G, 5, 1, 2), 2),
            ((G, 0, 1, 1), 1),
            ((G, 4, 2, 2), 0),
            ((G, 3, 0, 0), 1),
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
