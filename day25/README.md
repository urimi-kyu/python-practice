# Day 25 — 제너레이터

> 예상 시간 **약 30분** (개념 10분 + 문제 20분)
> 난이도: ★★★☆☆

## 오늘의 목표
- `yield` 로 값을 하나씩 만들어 내는 **제너레이터 함수**를 만든다.
- `next()` 와 `for` 로 제너레이터에서 값을 꺼내는 방법을 안다.
- 괄호 `( )` 로 만드는 **제너레이터 표현식**을 쓴다.

---

## 1. 개념 정리 (10분)

### 제너레이터란?
값을 **한꺼번에 리스트로 만들지 않고, 필요할 때 하나씩** 만들어 주는 객체예요.
함수 안에서 `return` 대신 `yield` 를 쓰면 제너레이터 함수가 돼요.

```python
def count_up(n):
    for i in range(1, n + 1):
        yield i            # 값을 하나 내보내고, 여기서 잠깐 멈춰요

gen = count_up(3)
print(next(gen))           # 1
print(next(gen))           # 2
print(next(gen))           # 3
# next(gen) 을 한 번 더 부르면 StopIteration 오류 (더 줄 값이 없다는 뜻)
```
- `yield` 를 만나면 값을 내보내고 **멈췄다가**, 다음 `next()` 때 **멈춘 자리부터** 다시 이어서 실행돼요.
- 함수를 불러도 바로 실행되지 않고, 제너레이터 객체만 돌려줘요. (`print(gen)` 은 `<generator object ...>`)

### `for` 와 `list()` 로 꺼내기
```python
for x in count_up(3):
    print(x)               # 1 2 3 (StopIteration 은 for 가 알아서 처리해요)

print(list(count_up(3)))   # [1, 2, 3]
```
- 제너레이터는 **한 번 다 꺼내면 끝**이에요. 다시 쓰려면 함수를 새로 불러야 해요.

### 상태를 기억하는 제너레이터
```python
def fib_forever():
    a, b = 0, 1
    while True:            # 끝이 없어도 괜찮아요. 필요한 만큼만 꺼내니까요
        yield a
        a, b = b, a + b

gen = fib_forever()
print([next(gen) for _ in range(5)])   # [0, 1, 1, 2, 3]
```
- 변수 `a`, `b` 가 `yield` 사이에서도 **그대로 유지**돼요.

### 제너레이터 표현식
리스트 컴프리헨션의 `[ ]` 를 `( )` 로 바꾸면 제너레이터가 돼요.
```python
squares = (x * x for x in range(1, 6))   # 아직 아무 값도 안 만들었어요
print(sum(squares))                      # 55  (sum 이 하나씩 꺼내 가요)
print(sum(x * x for x in range(1, 6)))   # 55  (함수 인자 하나면 괄호를 겹치지 않아도 돼요)
```
- 큰 데이터를 `sum`, `max`, `any` 등에 바로 넘길 때 메모리를 아낄 수 있어요.

### 패턴 정리
| 하고 싶은 일 | 쓰는 것 |
|---|---|
| 값을 하나씩 내보내기 | `yield 값` |
| 하나 꺼내기 | `next(gen)` |
| 전부 꺼내서 리스트로 | `list(gen)` |
| 한 줄로 만들기 | `(식 for x in 반복 if 조건)` |

---

## 2. 오늘의 문제 (20분)

`practice.py`를 열어 각 함수의 `pass`를 지우고 코드를 작성하세요.
다 쓰고 `practice.py`를 실행하면 문제별로 ✅ / ❌가 나와요.
**1~3번은 `return` 이 아니라 `yield` 로 값을 내보내는 제너레이터 함수예요.**

### 1. `countdown(n)` — 카운트다운 (★)
`n` 부터 `1` 까지 하나씩 `yield` 하는 제너레이터를 만드세요. `n` 이 0 이하면 아무것도 내보내지 않아요.
```
list(countdown(5))   → [5, 4, 3, 2, 1]
list(countdown(1))   → [1]
list(countdown(0))   → []
```
> 힌트: `for i in range(n, 0, -1):` 안에서 `yield i`

### 2. `fibonacci(n)` — 피보나치 (★★)
피보나치 수열의 **처음 `n` 개**를 하나씩 `yield` 하세요. (0, 1, 1, 2, 3, 5, …)
```
list(fibonacci(7))   → [0, 1, 1, 2, 3, 5, 8]
list(fibonacci(1))   → [0]
list(fibonacci(0))   → []
```
> 힌트: `a, b = 0, 1` 로 시작해서 `n` 번 반복하며 `yield a` 한 뒤 `a, b = b, a + b`

### 3. `chunks(items, size)` — 묶어서 내보내기 (★★)
리스트 `items` 를 `size` 개씩 잘라 **리스트 조각**을 차례로 `yield` 하세요. 마지막 조각은 모자라도 괜찮아요.
```
list(chunks([1, 2, 3, 4, 5], 2))   → [[1, 2], [3, 4], [5]]
list(chunks([1, 2, 3], 3))         → [[1, 2, 3]]
list(chunks([], 3))                → []
```
> 힌트: `range(0, len(items), size)` 로 시작 위치를 만들고, `items[i:i + size]` 를 `yield`

### 4. `long_words_upper(words, n)` — 긴 단어 모으기 (★★★) *(Day 11 컴프리헨션 복습)*
문자열 리스트 `words` 에서 **길이가 `n` 이상인** 단어만 골라 대문자로 바꾼 리스트와, 그 단어들의 **글자 수 합계**를 `(리스트, 합계)` 튜플로 돌려주세요.
- 리스트는 **리스트 컴프리헨션**, 합계는 **제너레이터 표현식**으로 만들어 보세요.
- 조건에 맞는 단어가 없으면 `([], 0)` 이에요.
```
long_words_upper(["apple", "fig", "kiwi", "go"], 4)   → (["APPLE", "KIWI"], 9)
long_words_upper(["python", "code", "is", "fun"], 3)  → (["PYTHON", "CODE", "FUN"], 13)
long_words_upper(["a", "bb"], 3)                      → ([], 0)
```
> 힌트: `upper = [w.upper() for w in words if len(w) >= n]` 를 먼저 만들고, `sum(len(w) for w in upper)`

---

## 3. 다 풀었다면
`solution.py`에서 모범 답안과 비교해 보세요. 다른 방법으로 풀었어도 결과가 같으면 정답이에요.
다음 시간(Day 26)에는 함수를 감싸서 기능을 더해 주는 **데코레이터 기초**를 배워요.
