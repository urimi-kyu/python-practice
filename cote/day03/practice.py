# 코테 문법 Day 03 연습 — 문제 설명은 README.md 를 보세요.
# 각 함수의 `pass`를 지우고 코드를 작성한 뒤, 이 파일을 실행하면 채점 결과가 나옵니다.


def parse_pairs(text):
    """1. 첫 줄 N, 다음 N줄의 정수 두 개를 (a, b) 튜플 리스트로 돌려주기 (남는 빈 줄·공백은 무시)"""
    result = text.split("\n")
    answer = []
    for i in range(int(result[0])):
        a,b = map(int,result[i+1].split())
        answer.append((a,b))
    return answer


def format_rows(grid):
    """2. 2차원 정수 리스트를 한 행당 한 줄, 숫자는 공백 하나로 이은 문자열로 (마지막에 줄바꿈 없음, 빈 리스트는 "")"""
    result = []
    for row in grid:
        result.append(" ".join(map(str,row)))
    return "\n".join(result)


def sorted_indices(nums):
    """3. 오름차순으로 세웠을 때 각 원소의 원래 칸 번호(0부터)를 순서대로 (동점은 칸 번호 작은 것이 먼저)"""
    return sorted(range(len(nums)),key = lambda X: nums[X])


def top_names(lines, k):
    """4. "이름 점수 점수 ..." 줄들에서 점수 합 큰 순(같으면 이름순) 앞의 k명 이름 리스트 (Day 01·02 복습)"""
    answer = {}
    for line in lines:
        result = line.split()
        answer[str(result[0])] = sum(map(int,result[1:]))
    return sorted(answer, key = lambda X: (-answer[X],X))[:k]



# ---------------- 채점 (아래는 고치지 않아도 됩니다) ----------------
CASES = [
    (
        "1. parse_pairs",
        parse_pairs,
        [
            (("3\n3 4\n1 2\n5 0\n",), [(3, 4), (1, 2), (5, 0)]),
            (("1\n-5 7",), [(-5, 7)]),
            (("0\n",), []),
            (("2\n  1   2  \n3 4\n\n",), [(1, 2), (3, 4)]),
        ],
    ),
    (
        "2. format_rows",
        format_rows,
        [
            (([[1, 2, 3], [4, 5, 6]],), "1 2 3\n4 5 6"),
            (([[7]],), "7"),
            (([],), ""),
            (([[-1, 0], [10, 200]],), "-1 0\n10 200"),
        ],
    ),
    (
        "3. sorted_indices",
        sorted_indices,
        [
            (([30, 10, 20, 10],), [1, 3, 2, 0]),
            (([3, 2, 1],), [2, 1, 0]),
            (([2, 2, 2],), [0, 1, 2]),
            (([],), []),
            (([-1, -5, 0],), [1, 0, 2]),
        ],
    ),
    (
        "4. top_names",
        top_names,
        [
            ((["kim 90 80 70", "lee 100 100 80", "park 50 50 50", "choi 100 100 80"], 2), ["choi", "lee"]),
            ((["kim 90 80 70", "lee 100 100 80", "park 50 50 50", "choi 100 100 80"], 3), ["choi", "lee", "kim"]),
            ((["b 1 2", "a 3"], 5), ["a", "b"]),
            ((["a 1"], 0), []),
            (([], 3), []),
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
