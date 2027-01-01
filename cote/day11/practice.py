# 코테 문법 Day 11 연습 — 문제 설명은 README.md 를 보세요.
# 각 함수의 `pass`를 지우고 코드를 작성한 뒤, 이 파일을 실행하면 채점 결과가 나옵니다.


def parse_grid(text):
    """1. 첫 줄 'n m', 이어서 붙어 있는 숫자 n줄 → 정수 격자"""
    pass


def walk_turn(n, m, r, c, d, commands):
    """2. L/R로 돌고 F로 한 칸 전진(격자 밖이면 무시)한 뒤의 (r, c, d). d: 0=북 1=동 2=남 3=서"""
    pass


def distinct_cells(commands):
    """3. (0, 0)에서 U/D/L/R로 움직일 때 지나간 서로 다른 칸의 수 (출발 칸 포함)"""
    pass


def rotate_text(text, k):
    """4. 입력 형식의 text를 시계 방향 90도씩 k번 돌린 뒤 같은 형식의 문자열로 (k는 아주 클 수 있음, Day 09 복습)"""
    pass


# ---------------- 채점 (아래는 고치지 않아도 됩니다) ----------------
CASES = [
    (
        "1. parse_grid",
        parse_grid,
        [
            (("2 3\n101\n010",), [[1, 0, 1], [0, 1, 0]]),
            (("1 1\n7",), [[7]]),
            (("3 2\n12\n34\n56\n",), [[1, 2], [3, 4], [5, 6]]),
        ],
    ),
    (
        "2. walk_turn",
        walk_turn,
        [
            ((3, 3, 1, 1, 0, "F"), (0, 1, 0)),
            ((3, 3, 1, 1, 0, "FF"), (0, 1, 0)),
            ((3, 3, 0, 0, 1, "RFLF"), (1, 1, 1)),
            ((2, 2, 0, 0, 0, "LLLL"), (0, 0, 0)),
            ((5, 5, 2, 2, 3, "LLF"), (2, 3, 1)),
            ((3, 3, 2, 0, 0, "R" * 11), (2, 0, 3)),
        ],
    ),
    (
        "3. distinct_cells",
        distinct_cells,
        [
            (("",), 1),
            (("UD",), 2),
            (("RRLL",), 3),
            (("RULD",), 4),
            (("UUUU",), 5),
            (("RRUULLDD",), 8),
            (("RL" * 50000,), 2),
        ],
    ),
    (
        "4. rotate_text",
        rotate_text,
        [
            (("2 3\n123\n456", 1), "3 2\n41\n52\n63"),
            (("2 3\n123\n456", 2), "2 3\n654\n321"),
            (("2 3\n123\n456", 4), "2 3\n123\n456"),
            (("3 1\n1\n2\n3", 1), "1 3\n321"),
            (("2 2\n10\n01", 1), "2 2\n01\n10"),
            (("2 3\n123\n456", 5), "3 2\n41\n52\n63"),
            (("2 3\n123\n456", 10**9), "2 3\n123\n456"),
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
