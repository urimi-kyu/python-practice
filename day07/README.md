# Day 07 — 종합 복습 (Day 01~06)

> 예상 시간 **약 30분** (개념 10분 + 문제 20분)
> 난이도: ★★☆☆☆

## 오늘의 목표
- 일주일 동안 배운 조건문, 반복문, 문자열 메서드, 리스트를 한 번에 섞어서 써 본다.
- "빈 결과에서 시작해 모으기(누적)" 패턴을 자유롭게 쓸 수 있다.
- 2차원 리스트를 중첩 반복문으로 다룰 수 있다.

---

## 1. 개념 정리 (10분)

새로운 문법은 없어요. 이번 주에 배운 도구를 한 장으로 다시 모아 봅니다.

### 조건문 + 반복문 (Day 02·03)
```python
for i in range(1, 6):          # 1, 2, 3, 4, 5
    if i % 2 == 0:             # 짝수인가?
        print(i, "짝수")
    else:
        print(i, "홀수")
```
> 여러 조건을 겹쳐 쓸 때는 **더 좁은 조건을 먼저** 검사하세요. (예: "6의 배수"를 "2의 배수"보다 먼저)

### 문자열 메서드 (Day 04)
```python
s = "  Hello World  "
print(s.strip())               # "Hello World"  (양끝 공백 제거)
print(s.lower())               # "  hello world  "
print(s.split())               # ['Hello', 'World']  (공백이 여러 개여도, 양끝 공백이 있어도 OK)
print("o" in "Hello")          # True
for ch in "abc":               # 문자열도 한 글자씩 반복할 수 있어요
    print(ch)
```

### 리스트 (Day 05·06)
```python
words = ["b", "a", "b"]
unique = []
for w in words:
    if w not in unique:        # 중복 제거
        unique.append(w)       # ['b', 'a']
print(sorted(unique))          # ['a', 'b']  (새 리스트, 원본은 그대로)
```

### 2차원 리스트 훑기 (Day 06)
```python
grid = [[1, 2, 3], [4, 5, 6]]
for row in grid:               # 행 하나씩
    for value in row:          # 그 행의 칸 하나씩
        print(value, end=" ")  # 1 2 3 4 5 6
```
인덱스로 접근할 때는 `grid[행][열]` 이에요. 행의 수는 `len(grid)`, 열의 수는 `len(grid[0])`.

### 패턴 정리
| 하고 싶은 일 | 패턴 |
|---|---|
| 개수 세기 | `count = 0` → 조건 맞을 때 `count += 1` |
| 조건에 맞는 것 모으기 | `result = []` → 조건 맞을 때 `append` |
| 변환해서 모으기 | `result = []` → 변환한 값을 `append` |

---

## 2. 오늘의 문제 (20분)

`practice.py`를 열어 각 함수의 `pass`를 지우고 코드를 작성하세요.
다 쓰고 `practice.py`를 실행하면 문제별로 ✅ / ❌가 나와요.
**값을 `print`하지 말고 `return`으로 돌려주세요.**

### 1. `fizzbuzz_list(n)` — 3과 5의 게임 (★) *(Day 02·03 복습)*
1부터 `n`까지 차례대로 다음 규칙으로 바꾼 리스트를 돌려주세요.
- 3과 5의 공배수(15의 배수) → `"FizzBuzz"`
- 3의 배수 → `"Fizz"`
- 5의 배수 → `"Buzz"`
- 그 외 → 숫자 그대로 (정수)

`n`이 0이면 빈 리스트예요.
```
fizzbuzz_list(5)   → [1, 2, 'Fizz', 4, 'Buzz']
fizzbuzz_list(3)   → [1, 2, 'Fizz']
fizzbuzz_list(1)   → [1]
fizzbuzz_list(0)   → []
```
> 힌트: `for i in range(1, n + 1):` 로 돌면서 `if / elif / else`. 15의 배수를 **가장 먼저** 검사하세요.

### 2. `count_vowels(text)` — 모음 세기 (★★) *(Day 04 복습)*
`text`에 들어 있는 모음 `a, e, i, o, u`의 개수를 돌려주세요. 대문자도 모음으로 세요.
```
count_vowels("Hello World")     → 3     (e, o, o)
count_vowels("AEIOU")           → 5
count_vowels("rhythm")          → 0
count_vowels("")                → 0
```
> 힌트: `text.lower()`로 먼저 소문자로 바꾸면 대문자를 따로 신경 쓰지 않아도 돼요. 그 뒤 한 글자씩 돌면서 `ch in "aeiou"` 로 검사하세요.

### 3. `unique_words(sentence)` — 단어 목록 만들기 (★★) *(Day 04·05 복습)*
문장에서 단어를 뽑아 **소문자로 바꾸고, 중복을 없앤 뒤, 사전순(오름차순)으로 정렬한 리스트**를 돌려주세요. 단어는 공백으로 구분하며, 공백이 여러 개이거나 양끝에 있어도 괜찮아야 해요.
```
unique_words("the cat and The dog")   → ['and', 'cat', 'dog', 'the']
unique_words("b a b")                 → ['a', 'b']
unique_words("  Hi   hi ")            → ['hi']
unique_words("")                      → []
```
> 힌트: `sentence.lower().split()` → 중복 제거 패턴(`not in`) → `sorted()`.

### 4. `transpose(grid)` — 행과 열 바꾸기 (★★★) *(Day 06 복습)*
직사각형 모양의 2차원 리스트 `grid`의 **행과 열을 바꾼** 새 2차원 리스트를 돌려주세요. (`grid[r][c]`가 결과의 `[c][r]`로 가요.) 빈 리스트가 들어오면 `[]`를 돌려주세요.
```
transpose([[1, 2, 3], [4, 5, 6]])   → [[1, 4], [2, 5], [3, 6]]
transpose([[1, 2]])                 → [[1], [2]]
transpose([[1], [2], [3]])          → [[1, 2, 3]]
transpose([])                       → []
```
> 힌트: 결과의 행 수는 원래의 열 수(`len(grid[0])`)예요. `for c in range(열의 수):` 로 돌며, 각 `c`마다 모든 행에서 `row[c]`를 모아 새 행을 만들고 `result`에 `append` 하세요. (`grid`가 비어 있는 경우를 먼저 처리!)

---

## 3. 다 풀었다면
`solution.py`에서 모범 답안과 비교해 보세요. 다른 방법으로 풀었어도 결과가 같으면 정답이에요.
다음 시간(Day 08)부터는 튜플·딕셔너리·집합을 배웁니다.
