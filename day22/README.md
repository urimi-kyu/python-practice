# Day 22 — 클래스와 객체지향 기초

> 예상 시간 **약 30분** (개념 10분 + 문제 20분)
> 난이도: ★★★☆☆

## 오늘의 목표
- `class` 로 "데이터 + 기능"을 하나로 묶는 방법을 익힌다.
- `__init__`, `self`, 속성(attribute), 메서드(method)가 무엇인지 안다.
- 3주차에 배운 예외 처리·`sorted(key=...)` 를 클래스와 함께 써 본다.

---

## 1. 개념 정리 (10분)

### 클래스와 객체
```python
class Dog:
    def __init__(self, name):      # 객체가 만들어질 때 자동으로 실행돼요
        self.name = name           # 속성: 객체가 가진 데이터

    def bark(self):                # 메서드: 객체가 할 수 있는 일
        return f"{self.name}: 멍멍!"

d = Dog("바둑이")                  # 객체(인스턴스) 만들기
print(d.name)                      # 바둑이
print(d.bark())                    # 바둑이: 멍멍!
```
- **클래스**는 설계도, **객체**는 그 설계도로 만든 실물이에요.
- 메서드의 첫 번째 매개변수는 항상 `self` 예요. "지금 이 객체 자신"을 뜻해요.
- 호출할 때는 `self` 를 적지 않아요: `d.bark()` (`Dog.bark(d)` 와 같은 뜻).

### 속성 바꾸기, 기본값
```python
class Box:
    def __init__(self, size=1):    # 기본값도 쓸 수 있어요
        self.size = size
        self.items = []            # 객체마다 자기만의 리스트를 가져요

    def add(self, item):
        self.items.append(item)

a = Box()
b = Box(5)
a.add("책")
print(a.items, b.items)            # ['책'] []   ← 서로 영향을 주지 않아요
```
- 값을 바꾸는 메서드는 보통 `return` 없이 `self.xxx` 만 고쳐요. (`None` 이 돌아와요)
- 객체마다 속성이 따로라서, 한 객체를 바꿔도 다른 객체는 그대로예요.

### 계산해서 돌려주는 메서드
```python
class Circle:
    def __init__(self, r):
        self.r = r

    def area(self):
        return 3 * self.r ** 2     # 속성은 꼭 self. 를 붙여서 읽어요

print(Circle(2).area())            # 12
```
- `__init__` 안의 `r` 은 지역 변수라 다른 메서드에서 안 보여요. 저장하려면 `self.r = r`.

### 패턴 정리
| 하고 싶은 일 | 쓰는 것 |
|---|---|
| 객체 만들 때 초기값 저장 | `__init__(self, ...)` 안에서 `self.x = x` |
| 객체의 기능 만들기 | `def 메서드(self, ...):` |
| 성공/실패 알려주기 | 메서드가 `True` / `False` 를 `return` |
| 객체 여러 개를 정렬 | `sorted(objs, key=lambda o: o.속성)` |

---

## 2. 오늘의 문제 (20분)

`practice.py`를 열어 각 클래스/함수의 `pass`를 지우고 코드를 작성하세요.
다 쓰고 `practice.py`를 실행하면 문제별로 ✅ / ❌가 나와요.
**값을 `print`하지 말고 `return`으로 돌려주세요.** (클래스 문제는 속성에 값을 저장하세요.)

### 1. `Clicker` 클래스 — 클릭 카운터 (★)
- `Clicker(start=0)` : 처음 값을 `start` 로 시작해요. 현재 값은 속성 `value` 에 저장해요.
- `click(n=1)` : `value` 를 `n` 만큼 늘려요.
- `reset()` : `value` 를 **처음 시작 값**(`start`)으로 되돌려요.
```
c = Clicker()
c.click(); c.click(3)
c.value        → 4

c = Clicker(10)
c.click(5); c.reset()
c.value        → 10
```
> 힌트: `__init__` 에서 `self.start = start`, `self.value = start` 둘 다 저장해 두세요.

### 2. `Rectangle` 클래스 — 직사각형 (★★)
- `Rectangle(width, height)` : 가로, 세로를 속성으로 저장해요.
- `area()` : 넓이 (가로 × 세로)
- `perimeter()` : 둘레 (2 × (가로 + 세로))
- `is_square()` : 정사각형이면 `True`, 아니면 `False`
```
r = Rectangle(3, 4)
r.area()        → 12
r.perimeter()   → 14
r.is_square()   → False

Rectangle(5, 5).is_square()   → True
```
> 힌트: 메서드 안에서는 `self.width`, `self.height` 로 값을 읽어요.

### 3. `BankAccount` 클래스 — 통장 (★★)
- `BankAccount(balance=0)` : 처음 잔액. 속성 `balance` 에 저장해요.
- `deposit(amount)` : `amount` 가 **0보다 크면** 잔액에 더하고 `True`, 아니면 아무것도 바꾸지 않고 `False`
- `withdraw(amount)` : `amount` 가 **0보다 크고 잔액 이하**이면 잔액에서 빼고 `True`, 아니면 바꾸지 않고 `False`
```
a = BankAccount(100)
a.withdraw(30)    → True    (잔액 70)
a.withdraw(100)   → False   (잔액 70 그대로)
a.deposit(50)     → True    (잔액 120)
a.deposit(-5)     → False
a.balance         → 120
```
> 힌트: 조건을 먼저 검사해서 안 맞으면 바로 `return False`.

### 4. `Student` 클래스와 `best_students(lines)` — 성적 정리 (★★★) *(Day 16·19 복습)*
- `Student(name, score)` : 이름과 점수를 저장해요.
- `Student` 의 `describe()` : `"이름: 점수점"` 형태의 문자열을 돌려줘요.
- `best_students(lines)` : `"이름,점수"` 형식의 문자열 리스트 `lines` 에서 `Student` 객체를 만들고, **점수가 높은 순**으로 `describe()` 결과를 리스트로 돌려주세요.
  - 쉼표가 없거나, 쉼표가 여러 개이거나, 점수가 정수가 아닌 줄은 **건너뛰어요**.
  - 점수가 같으면 **먼저 나온 사람**이 앞이에요.
```
Student("영희", 95).describe()   → "영희: 95점"

best_students(["철수,80", "영희,95", "민수,abc", "", "지수,95", "솔", "하나,70"])
→ ["영희: 95점", "지수: 95점", "철수: 80점", "하나: 70점"]

best_students(["a,x", "b"])   → []
```
> 힌트: 줄마다 `line.split(",")` → 조각이 2개일 때만 `try: Student(이름, int(점수))` / `except ValueError: continue` → `sorted(students, key=lambda s: -s.score)` (안정 정렬이라 동점은 원래 순서)

---

## 3. 다 풀었다면
`solution.py`에서 모범 답안과 비교해 보세요. 다른 방법으로 풀었어도 결과가 같으면 정답이에요.
다음 시간(Day 23)에는 클래스를 물려받는 **상속**을 배워요.
