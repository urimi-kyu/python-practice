# Day 04 연습 — 문제 설명은 README.md 를 보세요.
# 각 함수의 `pass`를 지우고 코드를 작성한 뒤, 이 파일을 실행하면 채점 결과가 나옵니다.


def count_vowels(s):
    """1. 모음(a, e, i, o, u) 개수 (대소문자 구분 없음)"""
    total = 0
    s = s.lower()
    for ch in s:
        if ch in "a,e,i,o,u":
            total += 1
    return total

def is_palindrome(s):
    """2. 회문이면 True (대소문자·공백 무시)"""
    s_sort = s.lower()
    s_sort = s_sort.replace(" ","") 
    if s_sort == s_sort[::-1]:
        return True
    else:
        return False
     

def capitalize_words(sentence):
    """3. 각 단어의 첫 글자만 대문자로, 단어 사이는 공백 한 칸"""
    sentence = sentence.split()
    sentence_li =[]
    for word in sentence:
        sentence_li.append(word[0].upper() + word[1::].lower())
    ans = " ".join(sentence_li)
    return ans

def compress(s):
    """4. 연속 문자 압축: "aaabcc" → "a3b1c2" """
    k = len(s)
    result = ""
    if s =="":
        return result
    else:
        current = s[0]
        count = 0
        for i in range(k):
            if s[i] == current:
                count += 1
            else:
                result += (str(current) + str(count))
                current = s[i]
                count = 1
                continue
        result += (str(current) + str(count))
    return result



# ---------------- 채점 (아래는 고치지 않아도 됩니다) ----------------
CASES = [
    (
        "1. count_vowels",
        count_vowels,
        [
            (("Hello",), 2),
            (("PYTHON",), 1),
            (("",), 0),
            (("rhythm",), 0),
            (("AEIOUaeiou",), 10),
        ],
    ),
    (
        "2. is_palindrome",
        is_palindrome,
        [
            (("Level",), True),
            (("A man a plan a canal Panama",), True),
            (("hello",), False),
            (("",), True),
            (("ab",), False),
            (("a",), True),
        ],
    ),
    (
        "3. capitalize_words",
        capitalize_words,
        [
            (("hello world",), "Hello World"),
            (("  pYTHON   is fun ",), "Python Is Fun"),
            (("",), ""),
            (("a",), "A"),
            (("   ",), ""),
        ],
    ),
    (
        "4. compress",
        compress,
        [
            (("aaabcc",), "a3b1c2"),
            (("abc",), "a1b1c1"),
            (("a",), "a1"),
            (("",), ""),
            (("zzzzzzzzzzzz",), "z12"),
            (("aabbaa",), "a2b2a2"),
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
