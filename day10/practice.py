# Day 10 연습 — 문제 설명은 README.md 를 보세요.
# 각 함수의 `pass`를 지우고 코드를 작성한 뒤, 이 파일을 실행하면 채점 결과가 나옵니다.


def head_tail(items, n):
    """1. (앞에서 n개, 뒤에서 n개) 튜플 — n 은 1 이상"""
    answer = []
    answer.append(items[:n:])
    answer.append(items[-n::])
    return tuple(answer)


def is_palindrome(text):
    """2. 대소문자·공백을 무시하고 회문이면 True"""
    text = text.lower().replace(" ","")
    if text == text[::-1]:
        return True
    else:
        return False


def chunk(nums, size=2):
    """3. size 개씩 잘라 리스트의 리스트로 (size 기본값 2)"""
    answer = []
    for i in range(0,len(nums),size):
        answer.append(nums[i:i+size:])
    return answer


def rotate_left(nums, k):
    """4. 왼쪽으로 k칸 회전한 새 리스트 (k 는 길이보다 클 수 있음)"""
    if len(nums) == 0:
        return []
    else:
        k %= len(nums)
        return nums[k:] + nums[:k]


# ---------------- 채점 (아래는 고치지 않아도 됩니다) ----------------
CASES = [
    (
        "1. head_tail",
        head_tail,
        [
            (([1, 2, 3, 4, 5], 2), ([1, 2], [4, 5])),
            (([1, 2, 3], 1), ([1], [3])),
            (([1, 2, 3], 3), ([1, 2, 3], [1, 2, 3])),
            ((["a", "b", "c", "d"], 2), (["a", "b"], ["c", "d"])),
        ],
    ),
    (
        "2. is_palindrome",
        is_palindrome,
        [
            (("level",), True),
            (("Never odd or even",), True),
            (("hello",), False),
            (("A man a plan a canal Panama",), True),
            (("",), True),
        ],
    ),
    (
        "3. chunk",
        chunk,
        [
            (([1, 2, 3, 4, 5],), [[1, 2], [3, 4], [5]]),
            (([1, 2, 3, 4, 5, 6], 3), [[1, 2, 3], [4, 5, 6]]),
            (([1, 2, 3], 5), [[1, 2, 3]]),
            (([],), []),
        ],
    ),
    (
        "4. rotate_left",
        rotate_left,
        [
            (([1, 2, 3, 4, 5], 2), [3, 4, 5, 1, 2]),
            (([1, 2, 3], 3), [1, 2, 3]),
            (([1, 2, 3], 4), [2, 3, 1]),
            (([], 3), []),
            (([1, 2, 3, 4], 0), [1, 2, 3, 4]),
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
