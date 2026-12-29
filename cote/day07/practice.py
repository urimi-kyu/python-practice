# 코테 문법 Day 07 연습 — 문제 설명은 README.md 를 보세요.
# 각 함수의 `pass`를 지우고 코드를 작성한 뒤, 이 파일을 실행하면 채점 결과가 나옵니다.


def make_grid(n, m, value):
    """1. n행 m열, 모든 칸이 value인 2차원 리스트 (행끼리 서로 영향을 주면 안 됨)"""
    return [[value] * m for _ in range(n)]


def add_grids(a, b):
    if a:
        row = len(a)
        col = len(a[0])
        c = [[0] * col for _ in range(row)]
        for i in range(row):
            for j in range(col):
                c[i][j] = a[i][j] + b[i][j]
        return c
    return []
    



def mirror(grid):
    """3. 각 행을 좌우로 뒤집은 새 격자 (원본 grid는 바뀌면 안 됨)"""
    return [row[::-1] for row in grid]


def rank_rows(grid):
    """4. 행의 합이 큰 순서대로 행 번호(0부터) 리스트, 합이 같으면 번호가 작은 행 먼저 (Day 01·06 복습)"""
    return sorted(range(len(grid)),key = lambda X: (-sum(grid[X]),X))


# ---------------- 채점 (아래는 고치지 않아도 됩니다) ----------------
def _make_then_edit(n, m, value):
    g = make_grid(n, m, value)
    if g and g[0]:
        g[0][0] = "X"  # 채점용: 한 칸만 바꿨을 때 다른 행이 같이 바뀌면 오답
    return g


def _add_then_check(a, b):
    a_before, b_before = [r[:] for r in a], [r[:] for r in b]
    result = add_grids(a, b)
    return result if (a == a_before and b == b_before) else "입력 격자를 바꿨어요"


def _mirror_then_check(grid):
    before = [r[:] for r in grid]
    result = mirror(grid)
    return result if grid == before else "원본 격자를 바꿨어요"


CASES = [
    (
        "1. make_grid",
        _make_then_edit,
        [
            ((2, 3, 0), [["X", 0, 0], [0, 0, 0]]),
            ((1, 2, "#"), [["X", "#"]]),
            ((0, 5, 1), []),
            ((3, 1, 9), [["X"], [9], [9]]),
        ],
    ),
    (
        "2. add_grids",
        _add_then_check,
        [
            (([[1, 2], [3, 4]], [[10, 20], [30, 40]]), [[11, 22], [33, 44]]),
            (([[5]], [[-5]]), [[0]]),
            (([[1, 2, 3]], [[1, 1, 1]]), [[2, 3, 4]]),
            (([], []), []),
        ],
    ),
    (
        "3. mirror",
        _mirror_then_check,
        [
            (([[1, 2, 3], [4, 5, 6]],), [[3, 2, 1], [6, 5, 4]]),
            (([["a", "b"]],), [["b", "a"]]),
            (([[7]],), [[7]]),
            (([],), []),
        ],
    ),
    (
        "4. rank_rows",
        rank_rows,
        [
            (([[1, 2], [5, 5], [3, 0]],), [1, 0, 2]),
            (([[4], [4], [9]],), [2, 0, 1]),
            (([[-1, -1], [0, -5], [-3, 0]],), [0, 2, 1]),
            (([],), []),
            (([[1], [1], [1]],), [0, 1, 2]),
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
