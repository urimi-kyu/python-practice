# 코테 문법 Day 10 연습 — 문제 설명은 README.md 를 보세요.
# 각 함수의 `pass`를 지우고 코드를 작성한 뒤, 이 파일을 실행하면 채점 결과가 나옵니다.


def copy_grid(grid):
    """1. grid와 값은 같지만 행까지 전부 새 리스트인 격자"""
    pass


def spread_once(grid):
    """2. 한 턴: 모든 1이 상하좌우의 0을 동시에 1로 만든 새 격자 (원본은 바뀌면 안 됨)"""
    pass


def life_step(grid):
    """3. 생명 게임 한 세대 뒤의 새 격자 (8방향 이웃, 동시 갱신, 원본은 바뀌면 안 됨)"""
    pass


def spread_then_rotate(grid, t, k):
    """4. spread_once를 t턴 한 뒤 시계 방향 90도씩 k번 돌린 격자 (t, k는 아주 클 수 있음, Day 09 복습)"""
    pass


# ---------------- 채점 (아래는 고치지 않아도 됩니다) ----------------
def _copy_check(grid):
    before = [r[:] for r in grid]
    result = copy_grid(grid)
    if result != before:
        return result
    if any(a is b for a, b in zip(result, grid)):
        return "행을 원본과 같이 쓰고 있어요 (row[:]로 새로 복사하세요)"
    result[0][0] = -1
    return before if grid == before else "복사본을 고쳤더니 원본이 바뀌었어요"


def _no_change(func):
    def wrapper(grid, *rest):
        before = [r[:] for r in grid]
        result = func(grid, *rest)
        return result if grid == before else "원본 격자를 바꿨어요"

    return wrapper


_spread_check = _no_change(spread_once)
_life_check = _no_change(life_step)
_combo_check = _no_change(spread_then_rotate)

CASES = [
    (
        "1. copy_grid",
        _copy_check,
        [
            (([[1, 2], [3, 4]],), [[1, 2], [3, 4]]),
            (([[5]],), [[5]]),
            (([[1, 2, 3]],), [[1, 2, 3]]),
        ],
    ),
    (
        "2. spread_once",
        _spread_check,
        [
            (([[0, 0, 0], [0, 1, 0], [0, 0, 0]],), [[0, 1, 0], [1, 1, 1], [0, 1, 0]]),
            (([[1, 0, 0], [0, 0, 0], [0, 0, 0]],), [[1, 1, 0], [1, 0, 0], [0, 0, 0]]),
            (([[1, 1], [1, 1]],), [[1, 1], [1, 1]]),
            (([[0, 0], [0, 0]],), [[0, 0], [0, 0]]),
            (([[0], [1], [0], [0]],), [[1], [1], [1], [0]]),
        ],
    ),
    (
        "3. life_step",
        _life_check,
        [
            (([[0, 0, 0], [1, 1, 1], [0, 0, 0]],), [[0, 1, 0], [0, 1, 0], [0, 1, 0]]),
            (([[1, 1], [1, 1]],), [[1, 1], [1, 1]]),
            (([[0, 0, 0], [0, 1, 0], [0, 0, 0]],), [[0, 0, 0], [0, 0, 0], [0, 0, 0]]),
            (([[1, 1, 0], [1, 0, 0], [0, 0, 0]],), [[1, 1, 0], [1, 1, 0], [0, 0, 0]]),
        ],
    ),
    (
        "4. spread_then_rotate",
        _combo_check,
        [
            (([[1, 0, 0], [0, 0, 0]], 1, 0), [[1, 1, 0], [1, 0, 0]]),
            (([[1, 0, 0], [0, 0, 0]], 1, 1), [[1, 1], [0, 1], [0, 0]]),
            (([[1, 0, 0], [0, 0, 0]], 2, 4), [[1, 1, 1], [1, 1, 0]]),
            (([[1, 0, 0], [0, 0, 0]], 10**9, 2), [[1, 1, 1], [1, 1, 1]]),
            (([[0, 0], [0, 0]], 10**9, 1), [[0, 0], [0, 0]]),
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
