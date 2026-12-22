# Day 20 연습 — 문제 설명은 README.md 를 보세요.
# 각 함수의 `pass`를 지우고 코드를 작성한 뒤, 이 파일을 실행하면 채점 결과가 나옵니다.


def number_lines(lines):
    """1. 각 줄 앞에 '1. ', '2. ' … 번호를 붙인 새 리스트 (enumerate)"""
    answer = []
    if lines:
        for i,line in enumerate(lines,start=1):
            answer.append(f"{i}. {line}")
        return answer
    else:
        return []


def find_indexes(nums, target):
    """2. 값이 target 인 곳의 인덱스를 작은 순서로 담은 리스트"""
    k = [i for i,num in enumerate(nums) if num == target]
    return sorted(k)


def check_numbers(nums):
    """3. (전부 양수인가, 짝수가 하나라도 있는가) 튜플 (all / any)"""
    A = all(x>0 for x in nums)
    B = any(x % 2 == 0 for x in nums)
    return A,B


def top_student(names, scores):
    """4. 점수가 가장 높은 사람의 이름 (동점이면 먼저 나온 사람, 비면 None)"""
    if names and scores:
        return max(zip(names,scores),key= lambda X: X[1])[0]
    else:
        return None
    

# ---------------- 채점 (아래는 고치지 않아도 됩니다) ----------------
CASES = [
    (
        "1. number_lines",
        number_lines,
        [
            ((["사과", "배"],), ["1. 사과", "2. 배"]),
            ((["a"],), ["1. a"]),
            (([],), []),
        ],
    ),
    (
        "2. find_indexes",
        find_indexes,
        [
            (([3, 1, 3, 2, 3], 3), [0, 2, 4]),
            (([5, 6], 7), []),
            (([], 1), []),
        ],
    ),
    (
        "3. check_numbers",
        check_numbers,
        [
            (([1, 2, 3],), (True, True)),
            (([1, 3, 5],), (True, False)),
            (([-2, 4],), (False, True)),
            (([],), (True, False)),
        ],
    ),
    (
        "4. top_student",
        top_student,
        [
            ((["철수", "영희", "민수"], [80, 95, 70]), "영희"),
            ((["하나", "가을", "나래"], [90, 100, 100]), "가을"),
            ((["솔"], [50]), "솔"),
            (([], []), None),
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
