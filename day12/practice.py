# Day 12 연습 — 문제 설명은 README.md 를 보세요.
# 각 함수의 `pass`를 지우고 코드를 작성한 뒤, 이 파일을 실행하면 채점 결과가 나옵니다.


def total_score(students):
    """1. 점수(score)의 합"""
    return sum(s["score"] for s in students)


def passed_names(students, cut):
    """2. 점수가 cut 이상인 학생의 이름 리스트 (Day 11 복습)"""
    return [s["name"] for s in students if s["score"] >= cut]


def group_by_city(people):
    """3. {도시: [이름, ...]} 딕셔너리"""
    answer = {}
    for person in people:
        if person["city"] not in answer:
            answer[person["city"]] = []
        answer[person["city"]].append(person["name"])
    return answer


def deep_get(data, keys, default=None):
    """4. 중첩 딕셔너리에서 keys를 차례로 따라간 값 (없으면 default)"""
    current = data
    for key in keys:
        if isinstance(current,dict) and key in current:
            current = current[key]
        else:
            return default
    return current


# ---------------- 채점 (아래는 고치지 않아도 됩니다) ----------------
S = [{"name": "민수", "score": 80}, {"name": "지연", "score": 95}, {"name": "철수", "score": 60}]
D = {"user": {"profile": {"age": 20}, "name": "민수"}}

CASES = [
    (
        "1. total_score",
        total_score,
        [
            (([{"name": "민수", "score": 80}, {"name": "지연", "score": 95}],), 175),
            (([{"name": "철수", "score": 70}, {"name": "영희", "score": 80}, {"name": "보라", "score": 90}],), 240),
            (([{"name": "a", "score": 0}],), 0),
            (([],), 0),
        ],
    ),
    (
        "2. passed_names",
        passed_names,
        [
            ((S, 80), ["민수", "지연"]),
            ((S, 96), []),
            ((S, 0), ["민수", "지연", "철수"]),
            (([], 50), []),
        ],
    ),
    (
        "3. group_by_city",
        group_by_city,
        [
            (
                ([{"name": "민수", "city": "서울"}, {"name": "지연", "city": "부산"}, {"name": "철수", "city": "서울"}],),
                {"서울": ["민수", "철수"], "부산": ["지연"]},
            ),
            (([{"name": "영희", "city": "대구"}],), {"대구": ["영희"]}),
            (([{"name": "a", "city": "x"}, {"name": "b", "city": "x"}],), {"x": ["a", "b"]}),
            (([],), {}),
        ],
    ),
    (
        "4. deep_get",
        deep_get,
        [
            ((D, ["user", "profile", "age"]), 20),
            ((D, ["user", "name"]), "민수"),
            ((D, ["user", "email"]), None),
            ((D, ["user", "email"], "없음"), "없음"),
            ((D, ["user", "profile", "age", "year"], -1), -1),
            ((D, []), D),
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
