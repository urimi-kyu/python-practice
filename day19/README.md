# Day 19 — 람다 / map / filter / zip

> 예상 시간 **약 30분** (개념 10분 + 문제 20분)
> 난이도: ★★☆☆☆

## 오늘의 목표
- `lambda` 로 이름 없는 짧은 함수를 만들 수 있다.
- `map`, `filter` 로 리스트의 모든 값을 바꾸거나 조건에 맞는 값만 골라낼 수 있다.
- `zip` 으로 두 리스트를 짝지어 함께 다룰 수 있다.
- Day 13에서 배운 `sorted` 의 `key` 와 함께 써 본다.

---

## 1. 개념 정리 (10분)

### 람다(lambda) — 한 줄짜리 함수
```python
def double(x):
    return x * 2

double2 = lambda x: x * 2     # 위와 똑같은 함수

print(double(5), double2(5))  # 10 10
print((lambda a, b: a + b)(3, 4))   # 7
```
- 형식: `lambda 매개변수: 반환할 식`
- `return` 을 쓰지 않아요. 식의 결과가 곧 반환값이에요.
- 한 번만 잠깐 쓸 함수를 넘길 때 편해요. 길어지면 그냥 `def` 를 쓰세요.

### map — 모든 값에 함수 적용
```python
nums = [1, 2, 3]
result = map(lambda x: x * 10, nums)
print(list(result))           # [10, 20, 30]
```
- `map` 은 바로 리스트가 아니라 **map 객체**를 돌려줘요. `list(...)` 로 감싸야 값이 보여요.

### filter — 조건에 맞는 값만 남기기
```python
nums = [1, 2, 3, 4, 5, 6]
evens = filter(lambda x: x % 2 == 0, nums)
print(list(evens))            # [2, 4, 6]
```
- 함수가 `True` 를 돌려주는 값만 남아요.
- 컴프리헨션으로도 같은 일을 할 수 있어요: `[x * 10 for x in nums]`, `[x for x in nums if x % 2 == 0]`. 편한 쪽을 쓰면 돼요.

### zip — 두 줄을 지퍼처럼 짝짓기
```python
names = ["철수", "영희", "민수"]
scores = [80, 95, 70]

print(list(zip(names, scores)))   # [('철수', 80), ('영희', 95), ('민수', 70)]
print(dict(zip(names, scores)))   # {'철수': 80, '영희': 95, '민수': 70}

for name, score in zip(names, scores):
    print(name, score)
```
- 길이가 다르면 **짧은 쪽**에서 멈춰요: `list(zip([1, 2, 3], ["a", "b"]))` → `[(1, 'a'), (2, 'b')]`

### sorted 의 key 에 람다 쓰기 (Day 13 복습)
```python
pairs = [("철수", 80), ("영희", 95), ("민수", 70)]
print(sorted(pairs, key=lambda p: p[1]))        # 점수 오름차순
print(sorted(pairs, key=lambda p: -p[1]))       # 점수 내림차순
print(sorted(pairs, key=lambda p: (-p[1], p[0])))  # 점수 내림차순, 같으면 이름순
```
- `key` 가 **튜플**을 돌려주면 앞에서부터 차례로 비교해요.

### 패턴 정리
| 하고 싶은 일 | 쓰는 것 |
|---|---|
| 한 줄 함수 | `lambda x: x + 1` |
| 모든 값 바꾸기 | `list(map(함수, 리스트))` |
| 조건에 맞는 것만 | `list(filter(함수, 리스트))` |
| 두 리스트 짝짓기 | `zip(a, b)`, `dict(zip(a, b))` |
| 복잡한 기준으로 정렬 | `sorted(x, key=lambda ...)` |

---

## 2. 오늘의 문제 (20분)

`practice.py`를 열어 각 함수의 `pass`를 지우고 코드를 작성하세요.
다 쓰고 `practice.py`를 실행하면 문제별로 ✅ / ❌가 나와요.
**값을 `print`하지 말고 `return`으로 돌려주세요.** 결과는 **리스트**로 돌려주세요 (`list(...)` 를 잊지 마세요).

### 1. `square_all(nums)` — 모두 제곱하기 (★)
숫자 리스트 `nums` 의 각 값을 제곱한 **새 리스트**를 돌려주세요. `map` 과 `lambda` 로 풀어 보세요.
```
square_all([1, 2, 3])    → [1, 4, 9]
square_all([-2, 0, 5])   → [4, 0, 25]
square_all([])           → []
```
> 힌트: `list(map(lambda x: x ** 2, nums))`

### 2. `keep_long(words, n)` — 긴 단어만 남기기 (★★)
문자열 리스트 `words` 에서 길이가 `n` **이상**인 단어만 원래 순서대로 남긴 리스트를 돌려주세요. `filter` 와 `lambda` 로 풀어 보세요.
```
keep_long(["apple", "fig", "banana", "kiwi"], 5)   → ["apple", "banana"]
keep_long(["apple", "fig", "banana", "kiwi"], 4)   → ["apple", "banana", "kiwi"]
keep_long(["a", "bb"], 3)                          → []
keep_long([], 1)                                   → []
```
> 힌트: `list(filter(lambda w: len(w) >= n, words))`

### 3. `make_scoreboard(names, scores)` — 점수표 만들기 (★★)
이름 리스트와 점수 리스트를 짝지어 `{이름: 점수}` 딕셔너리를 돌려주세요. 두 리스트 길이가 다르면 **짧은 쪽에 맞춰요**.
```
make_scoreboard(["철수", "영희"], [80, 95])        → {"철수": 80, "영희": 95}
make_scoreboard(["철수", "영희", "민수"], [80, 95]) → {"철수": 80, "영희": 95}
make_scoreboard([], [])                            → {}
```
> 힌트: `dict(zip(names, scores))`

### 4. `rank_names(names, scores)` — 등수대로 이름 나열 (★★★) *(Day 13 복습)*
이름과 점수를 짝지은 뒤, **점수가 높은 순**으로 이름만 담은 리스트를 돌려주세요. 점수가 같으면 **이름 가나다순**이에요.
```
rank_names(["철수", "영희", "민수"], [80, 95, 70])     → ["영희", "철수", "민수"]
rank_names(["하나", "가을", "나래"], [90, 90, 100])    → ["나래", "가을", "하나"]
rank_names(["솔"], [50])                               → ["솔"]
rank_names([], [])                                     → []
```
> 힌트: `pairs = list(zip(names, scores))` 로 짝을 만들고, `sorted(pairs, key=lambda p: (-p[1], p[0]))` 로 정렬한 뒤 이름만 꺼내세요.

---

## 3. 다 풀었다면
`solution.py`에서 모범 답안과 비교해 보세요. 다른 방법으로 풀었어도 결과가 같으면 정답이에요.
다음 시간(Day 20)에는 `enumerate` 와 자주 쓰는 내장 함수(`sum`, `min`, `max`, `any`, `all` 등)를 배웁니다.
