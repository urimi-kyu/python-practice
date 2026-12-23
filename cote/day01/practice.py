# 코테 문법 Day 01 연습 — 문제 설명은 README.md 를 보세요.
# 각 함수의 `pass`를 지우고 코드를 작성한 뒤, 이 파일을 실행하면 채점 결과가 나옵니다.
from collections import Counter  # 4번에서 쓸 수 있어요


def read_ints(line):
    """1. 공백으로 구분된 정수들이 든 한 줄 문자열을 정수 리스트로 (끝의 \\n, 여러 공백 처리)"""
    return list(map(int,line.split()))


def sort_points(points):
    """2. (x, y) 리스트를 y 오름차순, y가 같으면 x 내림차순으로 정렬해 돌려주기"""
    return sorted(points,key = lambda X: (X[1],-X[0]))


def shift_letters(s, k):
    """3. 알파벳만 k칸 뒤로 밀기 (대소문자 유지, z 다음은 a, 다른 글자는 그대로, k는 음수·26 초과 가능)"""
    result = []
    for ch in s:
        if ch in 'abcdefghijklmnopqrsvutwxyz':
            result.append(chr((ord(ch)-ord('a') + k) % 26 + ord('a')))
        elif ch in 'ABCDEFGHIJKLMNOPQRSVUTWXYZ':
            result.append(chr((ord(ch)-ord('A') + k) % 26 + ord('A')))
        else:
            result.append(ch)
    return "".join(result)
            


def most_frequent_letter(s):
    """4. 대소문자 구분 없이 가장 많이 나온 알파벳을 소문자로 (같으면 사전순 앞, 없으면 "") (Day 08 복습)"""
    s = s.lower()
    result = ""
    for ch in s:
        if ch.isalpha():
            result += ch
    cnt = Counter(result)
    if cnt:
        return min(cnt,key = lambda X: (-cnt[X],X))
    else:
        return ""



# ---------------- 채점 (아래는 고치지 않아도 됩니다) ----------------
CASES = [
    (
        "1. read_ints",
        read_ints,
        [
            (("5 3 10\n",), [5, 3, 10]),
            (("  -1   2 \n",), [-1, 2]),
            (("\n",), []),
            (("7",), [7]),
            (("100000 0 -3\n",), [100000, 0, -3]),
        ],
    ),
    (
        "2. sort_points",
        sort_points,
        [
            (([(1, 2), (3, 1), (2, 2)],), [(3, 1), (2, 2), (1, 2)]),
            (([(0, 0), (5, 0), (-5, 0)],), [(5, 0), (0, 0), (-5, 0)]),
            (([],), []),
            (([(2, -1), (2, 3), (1, -1)],), [(2, -1), (1, -1), (2, 3)]),
            (([(4, 4)],), [(4, 4)]),
        ],
    ),
    (
        "3. shift_letters",
        shift_letters,
        [
            (("abc", 1), "bcd"),
            (("xyz", 3), "abc"),
            (("Hello, World!", 13), "Uryyb, Jbeyq!"),
            (("b", -2), "z"),
            (("Zz 9", 27), "Aa 9"),
            (("", 5), ""),
        ],
    ),
    (
        "4. most_frequent_letter",
        most_frequent_letter,
        [
            (("Mississippi",), "i"),
            (("aAbB c!",), "a"),
            (("123 !?",), ""),
            (("",), ""),
            (("zzY y y",), "y"),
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
