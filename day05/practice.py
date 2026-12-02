# Day 05 연습 — 문제 설명은 README.md 를 보세요.
# 각 함수의 `pass`를 지우고 코드를 작성한 뒤, 이 파일을 실행하면 채점 결과가 나옵니다.


def swap_ends(nums):
    """1. 첫 원소와 마지막 원소를 바꾼 새 리스트 (원본은 그대로)"""
    
    if len(nums) <= 1:
        return nums
    else:
        A = nums.copy()
        last = A.pop()
        A.append(A[0])
        A[0] = last
        return A


def remove_duplicates(nums):
    """2. 중복 제거, 처음 나온 순서 유지"""
    ans = []
    for i in nums:
        if i not in ans:
            ans.append(i)
    return ans


def second_largest(nums):
    """3. 서로 다른 값 중 두 번째로 큰 값 (없으면 None)"""
    nums_list = []
    for i in nums:
        if i not in nums_list:
            nums_list.append(i)
    if len(nums_list) < 2:
        return None
    else:
        nums_list.remove(max(nums_list))
        return max(nums_list)


def longest_word(sentence):
    """4. 가장 긴 단어 (길이가 같으면 먼저 나온 것, 없으면 "")"""
    ans = ""
    sentences = sentence.split()
    for word in sentences:
        if len(word) > len(ans):
            ans = word
    return ans



# ---------------- 채점 (아래는 고치지 않아도 됩니다) ----------------
CASES = [
    (
        "1. swap_ends",
        swap_ends,
        [
            (([1, 2, 3],), [3, 2, 1]),
            (([1, 2, 3, 4],), [4, 2, 3, 1]),
            (([1, 2],), [2, 1]),
            (([5],), [5]),
            (([],), []),
        ],
    ),
    (
        "2. remove_duplicates",
        remove_duplicates,
        [
            (([1, 2, 2, 3, 1],), [1, 2, 3]),
            (([5, 5, 5],), [5]),
            ((["a", "b", "a"],), ["a", "b"]),
            (([3, 2, 1],), [3, 2, 1]),
            (([],), []),
        ],
    ),
    (
        "3. second_largest",
        second_largest,
        [
            (([3, 1, 4, 1, 5],), 4),
            (([7, 7, 6],), 6),
            (([5, 5, 5],), None),
            (([1],), None),
            (([2, 1],), 1),
            (([-1, -5, -3],), -3),
        ],
    ),
    (
        "4. longest_word",
        longest_word,
        [
            (("I love programming",), "programming"),
            (("cat dog",), "cat"),
            (("  hi   there  ",), "there"),
            (("a",), "a"),
            (("",), ""),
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
