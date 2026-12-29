# 코테 문법 Day 05 연습 — 문제 설명은 README.md 를 보세요.
# 각 함수의 `pass`를 지우고 코드를 작성한 뒤, 이 파일을 실행하면 채점 결과가 나옵니다.

from collections import Counter
def dedupe_keep_order(nums):
    """1. 처음 나온 순서를 지키면서 중복을 없앤 새 리스트"""
    seen = set()
    result = []
    for k in nums:
        if k not in seen:
            seen.add(k)
            result.append(k)
    return result


def sort_by_ones(nums):
    """2. 2진수에서 1의 개수가 적은 순, 같으면 값이 작은 순으로 정렬한 새 리스트"""
    return sorted(nums,key = lambda X: (bin(X).count("1"),X))


def convert_base(s, a, b):
    num = int(s, a)                    # 1) a진법 문자열 → 10진수 정수
    if num == 0:
        return "0"                     # 0은 아래 반복문이 돌지 않아서 따로 처리해요

    digits = "0123456789ABCDEF"        # 나머지 → 글자 (10~15는 A~F)
    result = []
    while num > 0:                     # 2) 10진수 → b진법
        result.append(digits[num % b]) # 나머지가 가장 낮은 자리예요
        num //= b
    return "".join(result[::-1])       # 나머지는 낮은 자리부터 쌓여서 뒤집어요


def common_letters(a, b):
    """4. 두 문자열에서 영어 소문자만 보고, 각 글자를 두 쪽 개수 중 작은 만큼 알파벳순으로 이은 문자열 (Day 01·04 복습)"""
    A = Counter(ch for ch in a if 'a' <= ch <= 'z')
    B = Counter(ch for ch in b if 'a' <= ch <= 'z')
    c = A & B
    return "".join(sorted(c.elements()))


# ---------------- 채점 (아래는 고치지 않아도 됩니다) ----------------
CASES = [
    (
        "1. dedupe_keep_order",
        dedupe_keep_order,
        [
            (([3, 1, 3, 2, 1],), [3, 1, 2]),
            (([5, 5, 5],), [5]),
            (([],), []),
            (([-1, 0, -1, 0],), [-1, 0]),
            (([4, 3, 2, 1],), [4, 3, 2, 1]),
        ],
    ),
    (
        "2. sort_by_ones",
        sort_by_ones,
        [
            (([5, 3, 8, 1],), [1, 8, 3, 5]),
            (([7, 6, 5, 4],), [4, 5, 6, 7]),
            (([],), []),
            (([2, 2, 1],), [1, 2, 2]),
            (([15, 8, 7, 16],), [8, 16, 7, 15]),
        ],
    ),
    (
        "3. convert_base",
        convert_base,
        [
            (("1010", 2, 10), "10"),
            (("ff", 16, 2), "11111111"),
            (("255", 10, 16), "FF"),
            (("0", 10, 2), "0"),
            (("A", 16, 8), "12"),
            (("FF", 16, 10), "255"),
        ],
    ),
    (
        "4. common_letters",
        common_letters,
        [
            (("aabbc", "abbbd"), "abb"),
            (("hello", "world"), "lo"),
            (("abc", "xyz"), ""),
            (("Aa가a", "aA1a"), "aa"),
            (("", "abc"), ""),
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
