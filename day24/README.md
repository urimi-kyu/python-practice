# Day 24 — 특수 메서드

> 예상 시간 **약 30분** (개념 10분 + 문제 20분)
> 난이도: ★★★☆☆

## 오늘의 목표
- `__str__`, `__repr__`, `__eq__` 로 객체를 출력하고 비교하는 방법을 익힌다.
- `__add__`, `__lt__` 로 `+`, `<`, `sorted` 가 내 클래스에서도 동작하게 만든다.
- `__len__`, `__getitem__`, `__contains__` 로 리스트처럼 쓰는 객체를 만든다.

---

## 1. 개념 정리 (10분)

### 특수 메서드란?
이름 앞뒤에 밑줄 두 개(`__`)가 붙은 메서드예요. 우리가 직접 부르지 않아도, 파이썬이 `print`, `+`, `==`, `len` 같은 동작을 만날 때 **알아서 호출**해요.
`__init__` 도 특수 메서드였어요!

### `__str__` 과 `__repr__` — 문자열 모양
```python
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):             # print(p), str(p) 에서 쓰여요 (사람이 읽기 좋게)
        return f"({self.x}, {self.y})"

    def __repr__(self):            # 리스트 안에 있을 때, 개발자용 표현
        return f"Point({self.x}, {self.y})"

p = Point(1, 2)
print(p)            # (1, 2)
print([p])          # [Point(1, 2)]
```
- 둘 다 **문자열을 `return`** 해야 해요. (`print` 가 아니에요)

### `__eq__` — `==` 비교
```python
class Point:
    ...
    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

print(Point(1, 2) == Point(1, 2))   # True  (정의하지 않으면 False 예요)
```
- 정의하지 않으면 "같은 객체인가?"를 비교해서, 값이 같아도 `False` 가 나와요.

### 연산자 만들기: `__add__`, `__lt__`
```python
class Point:
    ...
    def __add__(self, other):          # p + q
        return Point(self.x + other.x, self.y + other.y)

    def __lt__(self, other):           # p < q  (sorted, min, max 도 이걸 써요)
        return (self.x, self.y) < (other.x, other.y)

print(Point(1, 2) + Point(3, 4))                 # (4, 6)
print(sorted([Point(3, 1), Point(1, 5)]))        # [Point(1, 5), Point(3, 1)]
```
- `__add__` 는 보통 **새 객체를 만들어서** 돌려줘요. 원래 객체는 바꾸지 않아요.
- `__lt__` 하나만 만들어 두면 `sorted()` 가 `key` 없이도 정렬할 수 있어요.

### 리스트처럼 쓰기: `__len__`, `__getitem__`, `__contains__`
```python
class Bag:
    def __init__(self, items):
        self.items = list(items)

    def __len__(self):                 # len(b)
        return len(self.items)

    def __getitem__(self, i):          # b[0], b[1:3]
        return self.items[i]

    def __contains__(self, x):         # "사과" in b
        return x in self.items

b = Bag(["사과", "배", "감"])
print(len(b), b[0], b[1:], "배" in b)   # 3 사과 ['배', '감'] True
```

### 패턴 정리
| 쓰고 싶은 문법 | 정의할 메서드 |
|---|---|
| `print(obj)`, `str(obj)` | `__str__` |
| 리스트 안에 든 모습 | `__repr__` |
| `a == b` | `__eq__` |
| `a + b` | `__add__` |
| `a < b`, `sorted(...)` | `__lt__` |
| `len(obj)` | `__len__` |
| `obj[i]` | `__getitem__` |
| `x in obj` | `__contains__` |

---

## 2. 오늘의 문제 (20분)

`practice.py`를 열어 각 클래스/함수의 `pass`를 지우고 코드를 작성하세요.
다 쓰고 `practice.py`를 실행하면 문제별로 ✅ / ❌가 나와요.
**값을 `print`하지 말고 `return`으로 돌려주세요.**

### 1. `Point` — 좌표 (★)
- `Point(x, y)` : 속성 `x`, `y` 를 저장해요.
- `__str__` : `"(x, y)"` 형태의 문자열을 돌려줘요.
- `__repr__` : `"Point(x, y)"` 형태의 문자열을 돌려줘요.
- `__eq__` : `x`, `y` 가 모두 같으면 `True` 예요.
```
str(Point(1, 2))             → "(1, 2)"
repr(Point(1, 2))            → "Point(1, 2)"
Point(1, 2) == Point(1, 2)   → True
Point(1, 2) == Point(2, 1)   → False
```
> 힌트: `f"({self.x}, {self.y})"`

### 2. `Money` — 금액 (★★)
- `Money(amount)` : 정수 `amount` 를 속성으로 저장해요.
- `__add__` : 두 금액을 더한 **새 `Money`** 를 돌려줘요.
- `__lt__` : 금액이 더 작으면 `True` 예요. (그래서 `sorted` 가 동작해요)
- `__eq__` : 금액이 같으면 `True` 예요.
- `__str__` : 천 단위 쉼표를 붙여 `"1,500원"` 형태로 돌려줘요.
```
str(Money(1500) + Money(2500))           → "4,000원"
Money(100) < Money(200)                  → True
str(Money(0))                            → "0원"
[str(m) for m in sorted([Money(300), Money(100), Money(200)])]
                                         → ["100원", "200원", "300원"]
```
> 힌트: 쉼표 서식은 `f"{n:,}"` 예요. `f"{1500:,}"` → `'1,500'`

### 3. `Playlist` — 리스트처럼 쓰는 재생목록 (★★)
- `Playlist(songs)` : 노래 제목 리스트를 받아 저장해요. (원본 리스트를 바꾸지 않도록 복사해 두세요)
- `add(song)` : 노래를 맨 뒤에 추가해요. (돌려주는 값은 없어요)
- `__len__` : 노래 수를 돌려줘요.
- `__getitem__(i)` : `p[0]`, `p[-1]`, `p[1:3]` 처럼 쓸 수 있게 해요.
- `__contains__(song)` : `"제목" in p` 가 동작하게 해요.
```
p = Playlist(["A", "B", "C"])
p.add("D")
len(p)        → 4
p[0]          → "A"
p[-1]         → "D"
p[1:3]        → ["B", "C"]
"C" in p      → True
"Z" in p      → False
```
> 힌트: 안쪽에 진짜 리스트를 하나 두고, 그 리스트의 `len`, 인덱싱, `in` 에 맡기면 돼요.

### 4. `sum_money(texts)` — 금액 합계 (★★★) *(Day 16 예외 처리 복습)*
문자열 리스트 `texts` 를 받아요. 각 문자열을 `int` 로 바꿔 `Money` 로 만들고, 모두 더한 `Money` 를 **`str` 로** 돌려주세요.
- 숫자로 바꿀 수 없는 문자열은 **건너뛰어요** (`try/except ValueError`).
- 더할 수 있는 것이 하나도 없으면 `"0원"` 이에요.
- 2번의 `Money` 와 `+` 를 사용해 보세요.
```
sum_money(["1000", "abc", "2500"])   → "3,500원"
sum_money(["x", "y"])                → "0원"
sum_money([])                        → "0원"
```
> 힌트: `total = Money(0)` 에서 시작해 `total = total + Money(int(t))` 를 반복해요.

---

## 3. 다 풀었다면
`solution.py`에서 모범 답안과 비교해 보세요. 다른 방법으로 풀었어도 결과가 같으면 정답이에요.
다음 시간(Day 25)에는 `yield` 로 값을 하나씩 만들어 내는 **제너레이터**를 배워요.
