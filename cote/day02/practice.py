# 코테 문법 Day 02 연습 — 문제 설명은 README.md 를 보세요.
# 각 함수의 `pass`를 지우고 코드를 작성한 뒤, 이 파일을 실행하면 채점 결과가 나옵니다.
from collections import Counter  # 4번에서 쓸 수 있어요


def is_palindrome(s):
    """1. 양쪽 공백을 지우고 소문자로 바꾼 뒤, 앞뒤로 읽어도 같으면 True (빈 문자열은 True)"""
    t = s.lower().strip()
    if t[::-1] == t:
        return True
    else:
        return False


def count_overlap(s, sub):
    """2. s 안에 sub가 겹치는 경우까지 포함해 몇 번 나오는지 (sub는 비어 있지 않음)"""
    idx = 0
    answer = 0
    while(True):
        idx = s.find(sub,idx)
        if idx == -1:
            return answer
        answer += 1
        idx += 1

def rank_students(students):
    """3. (이름, 점수) 리스트를 점수 높은 순으로, 동점은 입력 순서 그대로 정렬해 돌려주기"""
    return sorted(students,key = lambda X: (-X[1]))



def top_two_letters(s):
    """4. 영어 알파벳만 대소문자 구분 없이 세어 많이 나온 순(같으면 알파벳순) 최대 두 글자를 소문자로 이어 붙이기, 없으면 "" (Day 01 복습)"""
    cnt = Counter(ch for ch in s.lower() if 'a' <=ch <= 'z')
    result = sorted(cnt,key = lambda X:(-cnt[X],X))
    if len(result) >=1:
        return "".join(result[:2])
    else:
        return ""






# ---------------- 채점 (아래는 고치지 않아도 됩니다) ----------------
CASES = [
    (
        "1. is_palindrome",
        is_palindrome,
        [
            (("Level",), True),
            (("  abba \n",), True),
            (("ab",), False),
            (("a b a",), True),
            (("",), True),
            (("Abc",), False),
        ],
    ),
    (
        "2. count_overlap",
        count_overlap,
        [
            (("aaaa", "aa"), 3),
            (("abababa", "aba"), 3),
            (("hello", "l"), 2),
            (("abc", "d"), 0),
            (("", "a"), 0),
            (("aaa", "aaaa"), 0),
        ],
    ),
    (
        "3. rank_students",
        rank_students,
        [
            ((  [("kim", 90), ("lee", 85), ("park", 90)],), [("kim", 90), ("park", 90), ("lee", 85)]),
            (([("b", 1), ("a", 1)],), [("b", 1), ("a", 1)]),
            (([],), []),
            (([("x", 0), ("y", 5), ("z", 0), ("w", 5)],), [("y", 5), ("w", 5), ("x", 0), ("z", 0)]),
        ],
    ),
    (
        "4. top_two_letters",
        top_two_letters,
        [
            (("Mississippi",), "is"),
            (("aAbBb c!",), "ba"),
            (("zz",), "z"),
            (("123 !?",), ""),
            (("",), ""),
            (("hello world",), "lo"),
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
