# Day 04 — 문자열 메서드

> 예상 시간 **약 30분** (개념 10분 + 문제 20분)
> 난이도: ★★☆☆☆

## 오늘의 목표
- 문자열의 길이, 인덱싱, 포함 여부(`in`)를 다룰 수 있다.
- `upper`/`lower`, `strip`, `replace`, `count`, `find` 같은 메서드를 쓸 수 있다.
- `split()`으로 자르고 `join()`으로 다시 붙일 수 있다.
- 반복문으로 문자열을 한 글자씩 훑으며 처리할 수 있다.

---

## 1. 개념 정리 (10분)

### 길이, 인덱싱, 포함 여부
```python
s = "Python"
print(len(s))        # 6
print(s[0])          # 'P'  (0번부터 시작)
print(s[-1])         # 'n'  (뒤에서 첫 번째)
print("th" in s)     # True
```
문자열은 **바뀌지 않아요(불변)**. 메서드는 항상 *새 문자열*을 돌려주고 원본은 그대로예요.

### 대소문자와 공백 정리
```python
s = "  Hello World  "
print(s.upper())     # "  HELLO WORLD  "
print(s.lower())     # "  hello world  "
print(s.strip())     # "Hello World"   (양쪽 공백 제거)
```

### 찾기와 바꾸기
```python
s = "banana"
print(s.count("a"))          # 3
print(s.find("n"))           # 2   (처음 나오는 위치, 없으면 -1)
print(s.replace("a", "o"))   # "bonono"
print(s.startswith("ba"))    # True
print(s.endswith("na"))      # True
```

### 쪼개고 붙이기: split / join
```python
words = "a b  c".split()      # ["a", "b", "c"]   (공백이 몇 개든 한 번에 정리)
print("-".join(words))        # "a-b-c"
print(" ".join(["I", "am"]))  # "I am"

print("1,2,3".split(","))     # ["1", "2", "3"]  (기준 문자 지정)
```

### 글자 종류 검사
```python
print("abc".isalpha())   # True  (전부 글자)
print("123".isdigit())   # True  (전부 숫자)
print("a1".isalpha())    # False
```

### 한 글자씩 훑기
```python
for ch in "hello":
    if ch == "l":
        print("l 발견!")
```

---

## 2. 오늘의 문제 (20분)

`practice.py`를 열어 각 함수의 `pass`를 지우고 코드를 작성하세요.
다 쓰고 `practice.py`를 실행하면 문제별로 ✅ / ❌가 나와요.
**값을 `print`하지 말고 `return`으로 돌려주세요.**

### 1. `count_vowels(s)` — 모음 개수 (★)
문자열 `s`에 들어 있는 모음(`a`, `e`, `i`, `o`, `u`)의 개수를 돌려주세요. **대소문자는 구분하지 않아요.**
```
count_vowels("Hello")        → 2
count_vowels("PYTHON")       → 1
count_vowels("rhythm")       → 0
```
> 힌트: 먼저 `s.lower()`로 통일하면 소문자 모음만 검사하면 돼요.

### 2. `is_palindrome(s)` — 회문 판별 (★★)
앞에서 읽으나 뒤에서 읽으나 같은 문자열을 회문이라고 해요. 문자열 `s`가 회문이면 `True`, 아니면 `False`를 돌려주세요. **대소문자와 공백은 무시해요.** 빈 문자열은 회문으로 봐요.
```
is_palindrome("Level")                        → True
is_palindrome("A man a plan a canal Panama")  → True
is_palindrome("hello")                        → False
```
> 힌트: 공백을 없애고(`replace(" ", "")`) 소문자로 바꾼 뒤, 뒤집은 문자열(`t[::-1]`)과 비교해 보세요.

### 3. `capitalize_words(sentence)` — 단어 첫 글자만 대문자로 (★★)
문장 `sentence`의 각 단어를 **첫 글자는 대문자, 나머지는 소문자**로 바꾸고, 단어 사이는 **공백 한 칸**으로 이어서 돌려주세요. 앞뒤·중간의 공백이 여러 개여도 정리해 주세요. 빈 문자열이면 빈 문자열이에요.
```
capitalize_words("hello world")          → "Hello World"
capitalize_words("  pYTHON   is fun ")   → "Python Is Fun"
capitalize_words("")                     → ""
```
> 힌트: `split()` → 단어마다 `word[0].upper() + word[1:].lower()` → `" ".join(...)`.

### 4. `compress(s)` — 연속 문자 압축 (★★★) *(Day 03 복습)*
같은 문자가 연속으로 나오면 `문자 + 연속 횟수`로 줄여서 돌려주세요. 한 글자만 있어도 `1`을 붙여요. 빈 문자열이면 빈 문자열이에요.
```
compress("aaabcc")   → "a3b1c2"
compress("abc")      → "a1b1c1"
compress("a")        → "a1"
compress("")         → ""
```
> 힌트: 현재 문자와 그 연속 횟수를 변수에 들고 `for`로 한 글자씩 훑으세요. 문자가 바뀌면 지금까지의 결과를 결과 문자열에 붙이고 새로 시작해요. 반복이 끝난 뒤 **마지막 묶음**을 붙이는 걸 잊지 마세요.

---

## 3. 다 풀었다면
`solution.py`에서 모범 답안과 비교해 보세요. 다른 방법으로 풀었어도 결과가 같으면 정답이에요.
