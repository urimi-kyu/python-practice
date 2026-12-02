# 1세트: 2문제 (하루치)

`solution01.py` 파일의 각 함수 안에 있는 `pass`를 지우고 코드를 작성하세요.
**`test_set01.py`(채점 파일)는 고치지 마세요.**

오늘은 **반복문과 문자열**의 아주 기본을 연습해요. 천천히 풀어도 괜찮아요!

---

### 1. `sum_of_digits(n)` — 각 자리 숫자의 합 (난이도: 쉬움)
`0` 이상의 정수 `n`이 있어요. `n`의 **각 자리 숫자를 모두 더한 값**을 돌려주세요.
```
sum_of_digits(123)    → 6      # 1 + 2 + 3
sum_of_digits(9)      → 9
sum_of_digits(1000)   → 1
sum_of_digits(0)      → 0
sum_of_digits(98765)  → 35     # 9 + 8 + 7 + 6 + 5
```
> 힌트: 숫자를 문자열로 바꾸면(`str(n)`) 한 글자씩 꺼낼 수 있어요. 각 글자를 `int(...)`로 다시 숫자로 바꿔서 더하세요. 또는 `n % 10`(마지막 자리)과 `n // 10`(마지막 자리 버리기)을 반복해도 돼요.

### 2. `count_vowels(s)` — 모음 개수 세기 (난이도: 쉬움)
영어 소문자로만 된 문자열 `s`에서 **모음(`a`, `e`, `i`, `o`, `u`)이 모두 몇 개**인지 돌려주세요. 빈 문자열이면 `0`이에요.
```
count_vowels("hello")       → 2     # e, o
count_vowels("python")      → 1     # o
count_vowels("aeiou")       → 5
count_vowels("rhythm")      → 0
count_vowels("banana")      → 3     # a, a, a
count_vowels("")            → 0
```
> 힌트: 글자를 하나씩 보면서 `"aeiou"` 안에 있는지(`ch in "aeiou"`) 확인하고, 맞으면 개수를 `1`씩 늘리세요.
