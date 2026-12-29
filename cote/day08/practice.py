# 코테 문법 Day 08 연습 — 문제 설명은 README.md 를 보세요.
# 각 함수의 `pass`를 지우고 코드를 작성한 뒤, 이 파일을 실행하면 채점 결과가 나옵니다.


def neighbors(n, m, r, c):
    """1. n행 m열 격자에서 (r, c)의 상하좌우 이웃 중 격자 안의 좌표 리스트 (북, 동, 남, 서 순서)"""
    pass


def count_ones(grid, r, c):
    """2. (r, c)의 상하좌우 이웃 중 값이 1인 칸의 개수 (자기 자신은 제외)"""
    pass


def final_position(n, m, r, c, commands):
    """3. U/D/L/R 명령대로 이동한 뒤의 (행, 열) 튜플 (격자 밖으로 나가는 명령은 무시)"""
    pass


def spread_once(grid):
    """4. 1인 칸의 상하좌우 이웃이 동시에 1이 된 새 격자 (원본 grid는 바뀌면 안 됨, Day 07 복습)"""
    pass


# ---------------- 채점 (아래는 고치지 않아도 됩니다) ----------------
def _spread_then_check(grid):
    before = [r[:] for r in grid]
    result = spread_once(grid)
    return result if grid == before else "원본 격자를 바꿨어요"


CASES = [
    (
        "1. neighbors",
        neighbors,
        [
            ((3, 3, 1, 1), [(0, 1), (1, 2), (2, 1), (1, 0)]),
            ((3, 3, 0, 0), [(0, 1), (1, 0)]),
            ((2, 3, 1, 2), [(0, 2), (1, 1)]),
            ((1, 1, 0, 0), []),
            ((3, 3, 2, 2), [(1, 2), (2, 1)]),
        ],
    ),
    (
        "2. count_ones",
        count_ones,
        [
            (([[0, 1, 0], [1, 0, 1], [0, 1, 0]], 1, 1), 4),
            (([[0, 1, 0], [1, 0, 1], [0, 1, 0]], 0, 0), 2),
            (([[1, 1], [1, 1]], 0, 1), 2),
            (([[1]], 0, 0), 0),
            (([[1, 0, 0], [0, 0, 0], [0, 0, 1]], 1, 1), 0),
        ],
    ),
    (
        "3. final_position",
        final_position,
        [
            ((3, 3, 0, 0, "RRDD"), (2, 2)),
            ((3, 3, 0, 0, "UL"), (0, 0)),
            ((2, 2, 1, 1, "RDLU"), (0, 0)),
            ((1, 5, 0, 2, "LLLLRRRR"), (0, 4)),
            ((4, 4, 1, 1, ""), (1, 1)),
        ],
    ),
    (
        "4. spread_once",
        _spread_then_check,
        [
            (([[0, 0, 0], [0, 1, 0], [0, 0, 0]],), [[0, 1, 0], [1, 1, 1], [0, 1, 0]]),
            (([[1, 0], [0, 0]],), [[1, 1], [1, 0]]),
            (([[1, 0, 0, 0]],), [[1, 1, 0, 0]]),
            (([[0, 0], [0, 0]],), [[0, 0], [0, 0]]),
            (([[1]],), [[1]]),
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
