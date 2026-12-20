# Day 24 연습 — 문제 설명은 README.md 를 보세요.
# 각 클래스/함수의 `pass`를 지우고 코드를 작성한 뒤, 이 파일을 실행하면 채점 결과가 나옵니다.


class Point:
    """1. 좌표: Point(x, y), __str__ → '(x, y)', __repr__ → 'Point(x, y)', __eq__ → x, y 모두 같으면 True"""
    pass


class Money:
    """2. 금액: Money(amount), __add__ → 새 Money, __lt__, __eq__, __str__ → '1,500원'"""
    pass


class Playlist:
    """3. 재생목록: Playlist(songs), add(song), __len__, __getitem__, __contains__"""
    pass


def sum_money(texts):
    """4. 문자열 리스트를 int → Money 로 더해 str 로 ('4,000원'). 숫자가 아닌 것은 건너뛰고, 없으면 '0원'"""
    pass


# ---------------- 채점 (아래는 고치지 않아도 됩니다) ----------------
# 클래스는 아래 도우미 함수가 객체를 만들고 동작시켜 본 뒤, 결과를 비교해요.
def run_point(a, b):
    p, q = Point(*a), Point(*b)
    return (str(p), repr(p), p == q)


def run_money(a, b):
    x, y = Money(a), Money(b)
    return (str(x + y), x < y, x == y, str(x), [str(m) for m in sorted([x, y, Money(0)])])


def run_playlist(songs, added):
    p = Playlist(songs)
    for s in added:
        p.add(s)
    n = len(p)
    first = p[0] if n else None
    last = p[-1] if n else None
    return (n, first, last, p[1:3], "C" in p, "Z" in p, songs)


CASES = [
    (
        "1. Point",
        run_point,
        [
            (((1, 2), (1, 2)), ("(1, 2)", "Point(1, 2)", True)),
            (((1, 2), (2, 1)), ("(1, 2)", "Point(1, 2)", False)),
            (((-3, 0), (-3, 0)), ("(-3, 0)", "Point(-3, 0)", True)),
        ],
    ),
    (
        "2. Money",
        run_money,
        [
            ((1500, 2500), ("4,000원", True, False, "1,500원", ["0원", "1,500원", "2,500원"])),
            ((200, 100), ("300원", False, False, "200원", ["0원", "100원", "200원"])),
            ((0, 0), ("0원", False, True, "0원", ["0원", "0원", "0원"])),
            ((1000000, 5), ("1,000,005원", False, False, "1,000,000원", ["0원", "5원", "1,000,000원"])),
        ],
    ),
    (
        "3. Playlist",
        run_playlist,
        [
            ((["A", "B", "C"], ["D"]), (4, "A", "D", ["B", "C"], True, False, ["A", "B", "C"])),
            ((["C"], []), (1, "C", "C", [], True, False, ["C"])),
            (([], ["C", "x", "y"]), (3, "C", "y", ["x", "y"], True, False, [])),
        ],
    ),
    (
        "4. sum_money",
        sum_money,
        [
            ((["1000", "abc", "2500"],), "3,500원"),
            ((["x", "y"],), "0원"),
            (([],), "0원"),
            ((["10", "-5", "1.5", " 7 "],), "12원"),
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
