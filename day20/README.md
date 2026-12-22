# Day 20 — enumerate와 내장 함수

> 예상 시간 **약 30분** (개념 10분 + 문제 20분)
> 난이도: ★★☆☆☆

## 오늘의 목표

- `enumerate` 로 번호(인덱스)와 값을 함께 꺼낼 수 있다.
- `sum`, `min`, `max`, `abs`, `round`, `len` 같은 내장 함수를 자유롭게 쓴다.
- `any`, `all` 로 "하나라도 / 전부" 조건을 한 줄로 검사한다.
- `min`, `max` 에 `key` 를 줘서 기준을 바꿔 본다. (Day 19 `zip` 복습)

---

## 1. 개념 정리 (10분)

### enumerate — 번호와 값을 함께

```python
fruits = ["사과", "배", "귤"]

for i, f in enumerate(fruits):
    print(i, f)
# 0 사과
# 1 배
# 2 귤

for i, f in enumerate(fruits, start=1):   # 번호를 1부터
    print(i, f)
```

- `range(len(fruits))` 로 인덱스를 만드는 것보다 읽기 쉬워요.
- `start=` 를 주면 시작 번호를 바꿀 수 있어요. (기본 0)
- `list(enumerate(["a", "b"]))` → `[(0, 'a'), (1, 'b')]`

### 자주 쓰는 내장 함수

```python
nums = [3, 1, 4, 1, 5]

print(len(nums))     # 5
print(sum(nums))     # 14
print(min(nums))     # 1
print(max(nums))     # 5
print(abs(-7))       # 7   (절댓값)
print(round(3.14159, 2))   # 3.14  (소수 둘째 자리까지)
print(sum(nums) / len(nums))   # 2.8  (평균)
```

- `min`, `max` 는 빈 리스트에 쓰면 오류가 나요. 빈 경우는 먼저 `if` 로 처리하세요.
- 문자열에도 쓸 수 있어요: `max(["apple", "fig"], key=len)` → `"apple"`

### min / max 의 key

```python
words = ["apple", "fig", "banana"]
print(max(words, key=len))          # banana  (가장 긴 단어)
print(min(words, key=len))          # fig     (가장 짧은 단어)

pairs = [("철수", 80), ("영희", 95)]
print(max(pairs, key=lambda p: p[1]))   # ('영희', 95)
```

- 기준값이 같은 것이 여러 개면 **먼저 나온 것**을 돌려줘요.

### any / all — 하나라도 / 전부

```python
nums = [2, 4, 7]
print(any(x % 2 == 1 for x in nums))   # True   (홀수가 하나라도 있나?)
print(all(x > 0 for x in nums))        # True   (전부 양수인가?)
print(any([]), all([]))                # False True
```

- `any` : 하나라도 `True` 면 `True`. 빈 목록이면 `False`.
- `all` : 전부 `True` 여야 `True`. 빈 목록이면 `True` (어긋나는 게 없으니까요).

### 패턴 정리

| 하고 싶은 일          | 쓰는 것                             |
| --------------------- | ----------------------------------- |
| 번호와 값 같이 순회   | `for i, v in enumerate(x, start=1)` |
| 합 / 최소 / 최대      | `sum(x)`, `min(x)`, `max(x)`        |
| 기준을 바꿔 최대·최소 | `max(x, key=...)`                   |
| 하나라도 만족?        | `any(조건 for v in x)`              |
| 전부 만족?            | `all(조건 for v in x)`              |

---

## 2. 오늘의 문제 (20분)

`practice.py`를 열어 각 함수의 `pass`를 지우고 코드를 작성하세요.
다 쓰고 `practice.py`를 실행하면 문제별로 ✅ / ❌가 나와요.
**값을 `print`하지 말고 `return`으로 돌려주세요.**

### 1. `number_lines(lines)` — 번호 붙이기 (★)

문자열 리스트 `lines` 의 각 줄 앞에 `1. `, `2. `, … 처럼 **1부터** 번호를 붙인 새 리스트를 돌려주세요.

```
number_lines(["사과", "배"])   → ["1. 사과", "2. 배"]
number_lines(["a"])            → ["1. a"]
number_lines([])               → []
```

> 힌트: `enumerate(lines, start=1)` 과 f-string 을 써 보세요.

### 2. `find_indexes(nums, target)` — 위치 모두 찾기 (★★)

`nums` 에서 값이 `target` 인 곳의 **인덱스(0부터)** 를 작은 순서대로 담은 리스트를 돌려주세요. 없으면 빈 리스트예요.

```
find_indexes([3, 1, 3, 2, 3], 3)   → [0, 2, 4]
find_indexes([5, 6], 7)            → []
find_indexes([], 1)                → []
```

> 힌트: `[i for i, v in enumerate(nums) if v == target]`

### 3. `check_numbers(nums)` — 전부? 하나라도? (★★)

튜플 `(전부 양수인가, 짝수가 하나라도 있는가)` 를 돌려주세요. 양수는 0보다 큰 수예요.

```
check_numbers([1, 2, 3])    → (True, True)
check_numbers([1, 3, 5])    → (True, False)
check_numbers([-2, 4])      → (False, True)
check_numbers([])           → (True, False)
```

> 힌트: `all(...)` 과 `any(...)`. 빈 리스트에서 둘이 어떻게 되는지 위 설명을 다시 보세요.

### 4. `top_student(names, scores)` — 1등 찾기 (★★★) _(Day 19 복습)_

이름 리스트와 점수 리스트(길이가 같음)에서 **점수가 가장 높은 사람의 이름**을 돌려주세요. 최고점이 여럿이면 **리스트에서 먼저 나온 사람**이에요. 둘 다 비어 있으면 `None` 을 돌려주세요.

```
top_student(["철수", "영희", "민수"], [80, 95, 70])   → "영희"
top_student(["하나", "가을", "나래"], [90, 100, 100]) → "가을"
top_student(["솔"], [50])                             → "솔"
top_student([], [])                                   → None
```

> 힌트: 빈 경우를 먼저 처리한 뒤, `max(zip(names, scores), key=lambda p: p[1])[0]`

---

## 3. 다 풀었다면

`solution.py`에서 모범 답안과 비교해 보세요. 다른 방법으로 풀었어도 결과가 같으면 정답이에요.
다음 시간(Day 21)에는 3주차 내용(재귀, 예외 처리, 파일, 모듈, 람다/map/filter/zip, 내장 함수)을 **종합 복습**합니다.
