# Day 26 — 데코레이터 기초

> 예상 시간 **약 30분** (개념 10분 + 문제 20분)
> 난이도: ★★★☆☆

## 오늘의 목표
- 함수를 다른 함수에 **값처럼 넘기고, 돌려받는** 방법을 안다.
- 함수를 감싸서 기능을 더해 주는 **데코레이터**(`@`)를 직접 만든다.
- 인자를 받는 데코레이터(`@repeat(3)` 같은 모양)의 구조를 익힌다.

---

## 1. 개념 정리 (10분)

### 함수도 값이에요
파이썬에서 함수는 변수에 담고, 인자로 넘기고, 돌려줄 수 있어요.
```python
def hello():
    return "안녕"

f = hello              # 괄호 없이 쓰면 "함수 자체"를 가리켜요
print(f())             # 안녕

def make_adder(n):     # 함수 안에서 함수를 만들어 돌려줄 수도 있어요
    def add(x):
        return x + n   # 바깥 함수의 n 을 기억해요 (클로저)
    return add

add3 = make_adder(3)
print(add3(10))        # 13
```

### 데코레이터란?
**함수를 받아서, 기능을 더한 새 함수를 돌려주는 함수**예요.
```python
def shout_twice(func):
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)    # 원래 함수 실행
        return result + result            # 결과에 기능을 더해요
    return wrapper

def hi():
    return "hi "

hi = shout_twice(hi)     # 이렇게 감싸는 걸
print(hi())              # hi hi

@shout_twice             # 위 한 줄을 이렇게 짧게 쓸 수 있어요
def bye():
    return "bye "
print(bye())             # bye bye
```
- `@데코레이터` 는 `함수 = 데코레이터(함수)` 와 똑같아요.
- `*args, **kwargs` 로 받으면 **어떤 인자의 함수든** 감쌀 수 있어요.

### 함수 이름 지키기: `functools.wraps`
감싸고 나면 `bye.__name__` 이 `"wrapper"` 로 바뀌어요. `wraps` 를 붙이면 원래 이름이 유지돼요.
```python
from functools import wraps

def shout_twice(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs) * 2
    return wrapper
```

### 호출 횟수 기억하기
함수도 객체라서 속성을 붙일 수 있어요.
```python
def count_it(func):
    def wrapper(*args, **kwargs):
        wrapper.calls += 1               # 부를 때마다 1 증가
        return func(*args, **kwargs)
    wrapper.calls = 0                    # 처음엔 0번
    return wrapper
```

### 인자를 받는 데코레이터 (3겹 구조)
`@repeat(3)` 처럼 쓰려면 "데코레이터를 만들어 주는 함수"가 한 겹 더 필요해요.
```python
def repeat(times):              # 1겹: 설정값 받기
    def decorator(func):        # 2겹: 함수 받기
        def wrapper(*args, **kwargs):   # 3겹: 실제 실행
            return [func(*args, **kwargs) for _ in range(times)]
        return wrapper
    return decorator

@repeat(3)                      # repeat(3) 이 decorator 를 돌려주고, 그게 함수를 감싸요
def hello():
    return "hi"
print(hello())                  # ['hi', 'hi', 'hi']
```

### 패턴 정리
| 하고 싶은 일 | 쓰는 것 |
|---|---|
| 함수에 기능 덧붙이기 | `@데코레이터` |
| 어떤 인자든 받기 | `wrapper(*args, **kwargs)` |
| 원래 이름 유지 | `@wraps(func)` |
| 설정값을 받는 데코레이터 | 함수 3겹 (`repeat(times)(func)`) |

---

## 2. 오늘의 문제 (20분)

`practice.py`를 열어 각 함수의 `pass`를 지우고 코드를 작성하세요.
다 쓰고 `practice.py`를 실행하면 문제별로 ✅ / ❌가 나와요.
**1~3번은 데코레이터를 만드는 문제**예요. 채점할 때 `@` 로 직접 붙여서 확인해요.

### 1. `shout(func)` — 외치기 (★)
문자열을 돌려주는 함수를 받아, **결과를 대문자로 바꾸고 끝에 `!` 를 붙이는** 데코레이터를 만드세요. `@wraps(func)` 로 원래 함수 이름도 유지하세요.
```python
@shout
def greet(name):
    return f"hello {name}"

greet("kim")          → "HELLO KIM!"
greet.__name__        → "greet"
```
> 힌트: `wrapper(*args, **kwargs)` 안에서 `func(*args, **kwargs).upper() + "!"`

### 2. `count_calls(func)` — 호출 횟수 세기 (★★)
감싼 함수를 부를 때마다 `wrapper.calls` 가 1씩 늘어나는 데코레이터를 만드세요. 처음엔 `0` 이고, 함수는 **각각 따로** 센답니다. 원래 함수의 결과는 그대로 돌려줘야 해요.
```python
@count_calls
def add(a, b):
    return a + b

add(1, 2); add(3, 4)
add.calls             → 2
```
> 힌트: `wrapper.calls = 0` 을 `return wrapper` 앞에 두고, `wrapper` 안에서 `wrapper.calls += 1`

### 3. `repeat(times)` — 여러 번 실행하기 (★★★)
`@repeat(3)` 처럼 쓰는 **인자를 받는 데코레이터**를 만드세요. 감싼 함수를 `times` 번 실행하고, **결과들을 리스트로** 돌려줘요. `times` 가 0 이면 빈 리스트예요.
```python
@repeat(3)
def hello():
    return "hi"

hello()               → ["hi", "hi", "hi"]
```
> 힌트: 함수 3겹. 가장 안쪽 `wrapper` 에서 `[func(*args, **kwargs) for _ in range(times)]`

### 4. `top_n_longest(words, n)` — 긴 단어 순위 (★★★) *(Day 13 정렬 복습)*
단어 리스트 `words` 에서 **글자 수가 긴 순서**로 `n` 개를 리스트로 돌려주세요. 길이가 같으면 **사전순(알파벳순)** 으로 먼저 오게 해요. 단어가 `n` 개보다 적으면 전부 돌려줘요.
```
top_n_longest(["pear", "fig", "apple", "kiwi"], 2)   → ["apple", "kiwi"]
top_n_longest(["b", "a", "cc"], 3)                   → ["cc", "a", "b"]
top_n_longest(["a", "b"], 0)                         → []
```
> 힌트: `sorted(words, key=lambda w: (-len(w), w))` 로 정렬한 뒤 `[:n]`

---

## 3. 다 풀었다면
`solution.py`에서 모범 답안과 비교해 보세요. 다른 방법으로 풀었어도 결과가 같으면 정답이에요.
다음 시간(Day 27)에는 파이썬에 기본으로 들어 있는 **표준 라이브러리 (collections, itertools)** 를 배워요.
