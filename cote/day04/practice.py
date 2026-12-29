# 코테 문법 Day 04 연습 — 문제 설명은 README.md 를 보세요.
# 각 함수의 `pass`를 지우고 코드를 작성한 뒤, 이 파일을 실행하면 채점 결과가 나옵니다.

from collections import Counter
def shift_letters(s, k):
    """1. 영어 알파벳만 k칸 뒤로 밀기 (z 다음은 a, 대소문자 유지, 다른 글자는 그대로, k는 음수·큰 값 가능)"""
    result = []
    for ch in s:
        if 'a' <= ch <= 'z':
            result.append(chr(ord('a') + (ord(ch)-ord('a') + k) % 26))
        elif "A" <= ch <= 'Z':
            result.append(chr(ord('A') + (ord(ch)-ord('A') + k) % 26))
        else:
            result.append(ch)
    return "".join(result)


def alpha_counts(s):
    """2. 영어 소문자 a~z의 개수를 길이 26 리스트로 (0번 칸이 a, 소문자 아닌 글자는 세지 않음)"""
    counts = [0] * 26
    for ch in s:
        if 'a' <= ch <='z':
            counts[ord(ch)-ord('a')] += 1
    return counts


def is_clean_palindrome(s):
    """3. 영어 알파벳·숫자만 남기고 대소문자 무시했을 때 앞뒤가 같으면 True (남는 글자가 없으면 True)"""
    result = []
    for ch in s.lower():
        if 'a' <= ch <= 'z':
            result.append(ch)
        elif ch in '0123456789':
            result.append(ch)
    if result[::-1] == result:
        return True
    else:
        return False


def rank_letters(s):
    """4. 영어 소문자를 많이 나온 순(같으면 알파벳순)으로 "글자=개수"를 공백으로 이은 문자열 (Day 01·02 복습)"""
    result = []
    for ch in s:
        if 'a' <= ch <= 'z':
            result.append(ch)
    cnt = Counter(result)
    que = sorted(cnt,key = lambda X:(-cnt[X],X))
    answer = []
    for key in que:
        line = f"{key}={cnt[key]}"
        answer.append(line)
    return " ".join(answer)


# ---------------- 채점 (아래는 고치지 않아도 됩니다) ----------------
CASES = [
    (
        "1. shift_letters",
        shift_letters,
        [
            (("Hello, World!", 3), "Khoor, Zruog!"),
            (("xyz", 3), "abc"),
            (("abc", -1), "zab"),
            (("AbZ", 27), "BcA"),
            (("가나 a1", 1), "가나 b1"),
            (("", 5), ""),
        ],
    ),
    (
        "2. alpha_counts",
        alpha_counts,
        [
            (("hello",), [0] * 4 + [1] + [0] * 2 + [1] + [0] * 3 + [2] + [0] * 2 + [1] + [0] * 11),
            (("",), [0] * 26),
            (("aAa1 가",), [2] + [0] * 25),
            (("z",), [0] * 25 + [1]),
        ],
    ),
    (
        "3. is_clean_palindrome",
        is_clean_palindrome,
        [
            (("A man, a plan, a canal: Panama",), True),
            (("race a car",), False),
            (("0P",), False),
            ((".,",), True),
            (("ab가ba",), True),
            (("ab가bc",), False),
        ],
    ),
    (
        "4. rank_letters",
        rank_letters,
        [
            (("hello world",), "l=3 o=2 d=1 e=1 h=1 r=1 w=1"),
            (("zzz aa",), "z=3 a=2"),
            (("Bb가a",), "a=1 b=1"),
            (("123 ABC",), ""),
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
