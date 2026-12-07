# Day 11 — 컴프리헨션

> 예상 시간 **약 30분** (개념 10분 + 문제 20분)
> 난이도: ★★☆☆☆

## 오늘의 목표
- 리스트 컴프리헨션으로 `for` + `append` 코드를 한 줄로 줄일 수 있다.
- 조건(`if`)을 붙여 원하는 값만 골라 담을 수 있다.
- 딕셔너리·집합 컴프리헨션과 이중 `for` 컴프리헨션을 읽고 쓸 수 있다.

---

## 1. 개념 정리 (10분)

### 리스트 컴프리헨션 — `[식 for 변수 in 반복가능한것]`
리스트를 만드는 `for` 문을 한 줄로 쓰는 방법이에요.
```python
# 기존 방식
squares = []
for n in [1, 2, 3, 4]:
    squares.append(n * n)

# 컴프리헨션
squares = [n * n for n in [1, 2, 3, 4]]
print(squares)      # [1, 4, 9, 16]
```
읽는 순서: "`[1, 2, 3, 4]` 의 각 `n` 에 대해 `n * n` 을 모은 리스트".

### 조건 붙이기 — `if`
맨 뒤에 `if`를 붙이면 **조건이 참인 것만** 담아요.
```python
nums = [1, 2, 3, 4, 5, 6]
print([n for n in nums if n % 2 == 0])         # [2, 4, 6]
print([n * 10 for n in nums if n > 4])          # [50, 60]
```
> ⚠️ `if`가 **맨 뒤**에 오면 "거르기"예요. 값을 바꿔 담는 `if ... else ...` 는 **앞쪽**에 써요.
> `["짝" if n % 2 == 0 else "홀" for n in nums]` → 개수는 그대로, 값만 바뀜

### 딕셔너리 컴프리헨션 — `{키: 값 for ...}`
```python
words = ["apple", "kiwi"]
print({w: len(w) for w in words})      # {'apple': 5, 'kiwi': 4}
```

### 집합 컴프리헨션 — `{식 for ...}`
중괄호지만 `키: 값`이 없으면 집합이에요. **중복이 자동으로 사라져요.**
```python
print({len(w) for w in ["aa", "bb", "ccc"]})   # {2, 3}
```
> 빈 `{}` 는 집합이 아니라 **빈 딕셔너리**예요. 빈 집합은 `set()`.

### 이중 for — 2차원 리스트 펼치기
`for`를 두 개 쓸 때는 **바깥 for가 먼저**, 안쪽 for가 나중이에요. (일반 `for` 문을 쓰던 순서 그대로)
```python
matrix = [[1, 2], [3, 4], [5]]
flat = [x for row in matrix for x in row]
print(flat)      # [1, 2, 3, 4, 5]
```
위 코드는 아래와 같아요.
```python
flat = []
for row in matrix:
    for x in row:
        flat.append(x)
```

### 언제 쓰면 좋을까?
- 한 줄로 **읽기 쉬울 때**만 써요. 조건이 복잡해지면 그냥 `for` 문이 더 나아요.
- 컴프리헨션 안의 변수(`n`, `row`, `x`)는 밖으로 새어 나오지 않아요.

### 복습 — 슬라이싱 (Day 10)
컴프리헨션 안에서도 슬라이싱을 쓸 수 있어요. `[s[::-1] for s in words]` → 각 문자열을 뒤집은 리스트.

---

## 2. 오늘의 문제 (20분)

`practice.py`를 열어 각 함수의 `pass`를 지우고 코드를 작성하세요.
다 쓰고 `practice.py`를 실행하면 문제별로 ✅ / ❌가 나와요.
**값을 `print`하지 말고 `return`으로 돌려주세요.** 가능하면 컴프리헨션으로 풀어 보세요.

### 1. `squares_of_evens(nums)` — 짝수의 제곱 (★)
정수 리스트 `nums`에서 **짝수만** 골라 각각 제곱한 리스트를 돌려주세요. 순서는 그대로예요. 짝수가 없으면 `[]` 이에요.
```
squares_of_evens([1, 2, 3, 4, 5, 6])   → [4, 16, 36]
squares_of_evens([1, 3, 5])            → []
squares_of_evens([-2, 0, 3])           → [4, 0]
squares_of_evens([])                   → []
```
> 힌트: `[n * n for n in nums if n % 2 == 0]`

### 2. `word_lengths(words)` — 단어별 글자 수 (★★)
문자열 리스트 `words`를 받아 **{단어: 글자 수}** 딕셔너리를 돌려주세요. 같은 단어가 여러 번 나와도 키는 하나예요.
```
word_lengths(["apple", "kiwi", "banana"])   → {"apple": 5, "kiwi": 4, "banana": 6}
word_lengths(["a", "bb", "a"])              → {"a": 1, "bb": 2}
word_lengths(["python"])                    → {"python": 6}
word_lengths([])                            → {}
```
> 힌트: `{w: len(w) for w in words}`

### 3. `reverse_each(words)` — 각 단어 뒤집기 (★★) *(Day 10 복습)*
문자열 리스트 `words`의 **각 문자열을 거꾸로 뒤집은** 새 리스트를 돌려주세요. 순서는 그대로예요. 빈 문자열은 빈 문자열 그대로예요.
```
reverse_each(["abc", "hello"])         → ["cba", "olleh"]
reverse_each(["level", "ab", "xyz"])   → ["level", "ba", "zyx"]
reverse_each(["a", ""])                → ["a", ""]
reverse_each([])                       → []
```
> 힌트: 슬라이싱 `[::-1]` 과 컴프리헨션을 합치면 한 줄이에요.

### 4. `flatten_odds(matrix)` — 홀수만 펼치기 (★★★)
2차원 리스트 `matrix`(리스트의 리스트)를 한 줄로 펼치되, **홀수만** 담은 리스트를 돌려주세요. 순서는 "윗줄부터, 왼쪽부터"예요. 안쪽 리스트가 비어 있을 수도 있어요.
```
flatten_odds([[1, 2, 3], [4, 5], [6]])   → [1, 3, 5]
flatten_odds([[2, 4], [6]])              → []
flatten_odds([[], [7, 8, 9]])            → [7, 9]
flatten_odds([[-3, -2], [1]])            → [-3, 1]
flatten_odds([])                         → []
```
> 힌트: 이중 `for` 뒤에 `if`를 붙여요. `[x for row in matrix for x in row if x % 2 == 1]`
> 파이썬에서 `-3 % 2` 는 `1` 이라서 음수 홀수도 같은 식으로 걸러져요.

---

## 3. 다 풀었다면
`solution.py`에서 모범 답안과 비교해 보세요. 다른 방법으로 풀었어도 결과가 같으면 정답이에요.
다음 시간(Day 12)에는 중첩 자료구조(리스트 안의 딕셔너리 등)를 배웁니다.
