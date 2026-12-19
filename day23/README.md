# Day 23 — 상속

> 예상 시간 **약 30분** (개념 10분 + 문제 20분)
> 난이도: ★★★☆☆

## 오늘의 목표
- `class 자식(부모):` 로 부모 클래스의 속성과 메서드를 물려받는 방법을 익힌다.
- 메서드 **오버라이딩**(덮어쓰기)과 `super()` 사용법을 안다.
- `isinstance` 로 객체의 종류를 확인하고, 어제 배운 클래스·`sorted(key=...)` 와 함께 써 본다.

---

## 1. 개념 정리 (10분)

### 상속 기본
```python
class Animal:
    def __init__(self, name):
        self.name = name

    def eat(self):
        return f"{self.name}이(가) 먹어요"

class Dog(Animal):                 # Animal 을 물려받아요
    def bark(self):
        return f"{self.name}: 멍멍!"

d = Dog("바둑이")                  # __init__ 도 부모 것을 그대로 써요
print(d.eat())                     # 바둑이이(가) 먹어요  ← 부모 메서드
print(d.bark())                    # 바둑이: 멍멍!        ← 자식 메서드
```
- 부모(상위) 클래스의 속성과 메서드를 자식(하위) 클래스가 그대로 쓸 수 있어요.
- 자식에는 **새 기능만** 적으면 돼요. 코드를 복사해서 붙일 필요가 없어요.

### 오버라이딩: 같은 이름으로 덮어쓰기
```python
class Animal:
    def speak(self):
        return "..."

class Cat(Animal):
    def speak(self):               # 부모와 같은 이름 → 자식 것이 우선이에요
        return "야옹"

print(Animal().speak())            # ...
print(Cat().speak())               # 야옹
```
- 자식이 부모와 **같은 이름**의 메서드를 만들면, 자식 객체에서는 자식 메서드가 실행돼요.

### `super()` — 부모 기능을 부르기
```python
class Person:
    def __init__(self, name):
        self.name = name

class Student(Person):
    def __init__(self, name, grade):
        super().__init__(name)     # 부모의 __init__ 을 먼저 실행
        self.grade = grade         # 자식만의 속성을 추가

s = Student("민수", 3)
print(s.name, s.grade)             # 민수 3
```
- 자식이 `__init__` 을 새로 만들면 부모의 `__init__` 은 **자동으로 실행되지 않아요.**
  `super().__init__(...)` 으로 직접 불러 줘야 해요. (`self` 는 적지 않아요)
- 일반 메서드에서도 `super().메서드()` 로 부모 버전을 호출하고 거기에 더할 수 있어요.

### `isinstance` — 종류 확인
```python
d = Dog("바둑이")
print(isinstance(d, Dog))          # True
print(isinstance(d, Animal))       # True   ← 자식은 부모의 한 종류이기도 해요
print(isinstance(Animal("x"), Dog))  # False
```

### 패턴 정리
| 하고 싶은 일 | 쓰는 것 |
|---|---|
| 부모를 물려받기 | `class 자식(부모):` |
| 부모 동작을 바꾸기 | 같은 이름으로 메서드를 다시 정의 (오버라이딩) |
| 부모 동작 + 추가 | `super().메서드(...)` 호출 후 덧붙이기 |
| 자식 `__init__` 에서 부모 속성 만들기 | `super().__init__(...)` |
| 객체 종류 확인 | `isinstance(객체, 클래스)` |

---

## 2. 오늘의 문제 (20분)

`practice.py`를 열어 각 클래스/함수의 `pass`를 지우고 코드를 작성하세요.
다 쓰고 `practice.py`를 실행하면 문제별로 ✅ / ❌가 나와요.
**값을 `print`하지 말고 `return`으로 돌려주세요.**

### 1. `Animal`, `Dog`, `Cat` — 동물 소리 (★)
- `Animal(name)` : 이름을 속성 `name` 에 저장해요.
  - `speak()` : 문자열 `"..."` 을 돌려줘요.
  - `intro()` : `"이름: 소리"` 형태의 문자열을 돌려줘요. (소리는 `self.speak()` 의 결과)
- `Dog` : `Animal` 을 물려받고, `speak()` 가 `"멍멍"` 을 돌려줘요.
- `Cat` : `Animal` 을 물려받고, `speak()` 가 `"야옹"` 을 돌려줘요.
- `intro()` 는 **`Animal` 에만** 만들고 `Dog`, `Cat` 에서는 다시 만들지 않아요.
```
Animal("동물").intro()   → "동물: ..."
Dog("바둑이").intro()    → "바둑이: 멍멍"
Cat("나비").speak()      → "야옹"
```
> 힌트: `intro` 안에서 `self.speak()` 를 부르면, 객체의 종류에 맞는 `speak` 가 실행돼요.

### 2. `Employee`, `Manager` — 월급 계산 (★★)
- `Employee(name, salary)` : 이름과 월급을 저장해요. `pay()` 는 월급(`salary`)을 돌려줘요.
- `Manager(name, salary, bonus)` : `Employee` 를 물려받아요. `bonus` 도 저장하고, `pay()` 는 **월급 + 보너스** 를 돌려줘요.
- `Manager.__init__` 에서 `super().__init__` 을, `pay` 에서 `super().pay()` 를 사용해 보세요.
```
Employee("철수", 3000000).pay()           → 3000000
Manager("영희", 4000000, 500000).pay()    → 4500000
Manager("영희", 4000000, 500000).name     → "영희"
```
> 힌트: `return super().pay() + self.bonus`

### 3. `LimitedAccount` — 출금 한도 통장 (★★)
`practice.py` 에는 이미 `Account` 클래스가 완성되어 있어요. (Day 22의 `BankAccount` 와 같은 동작)
- `deposit(amount)` : `amount > 0` 이면 더하고 `True`, 아니면 `False`
- `withdraw(amount)` : `0 < amount <= 잔액` 이면 빼고 `True`, 아니면 `False`

`LimitedAccount(balance, limit)` 을 `Account` 를 물려받아 만드세요.
- `limit` 은 **한 번에 출금할 수 있는 최대 금액**이에요. (속성 `limit`)
- `withdraw(amount)` 는 `amount` 가 `limit` 을 **넘으면** 잔액을 바꾸지 않고 `False` 를 돌려줘요.
- 한도 이내라면 원래 `Account.withdraw` 와 똑같이 동작해요. (`super().withdraw(amount)`)
- `deposit` 은 다시 만들지 않아요.
```
a = LimitedAccount(1000, 300)
a.withdraw(500)   → False   (한도 초과, 잔액 1000)
a.withdraw(300)   → True    (잔액 700)
a.deposit(100)    → True    (잔액 800)
a.withdraw(2000)  → False   (한도도 넘고 잔액도 부족)
```
> 힌트: 한도 검사를 먼저 하고, 통과하면 `return super().withdraw(amount)` 로 나머지를 맡겨요.

### 4. `payroll(staff)` — 급여 명세 (★★★) *(Day 13·22 복습)*
2번의 `Employee`, `Manager` 객체가 섞여 있는 리스트 `staff` 를 받아요.
**지급액(`pay()`)이 큰 순서**로 정렬해서 문자열 리스트를 돌려주세요.
- 일반 직원: `"이름: 지급액원"`
- 매니저(`Manager`): `"이름(매니저): 지급액원"`
- 지급액이 같으면 **먼저 나온 사람**이 앞이에요.
- 매니저인지는 `isinstance(obj, Manager)` 로 확인해요.
```
staff = [Employee("철수", 3000000), Manager("영희", 4000000, 500000), Employee("민수", 3000000)]
payroll(staff)
→ ["영희(매니저): 4500000원", "철수: 3000000원", "민수: 3000000원"]

payroll([])   → []
```
> 힌트: `sorted(staff, key=lambda p: -p.pay())` (안정 정렬이라 동점은 원래 순서) → 하나씩 문자열로 바꾸기

---

## 3. 다 풀었다면
`solution.py`에서 모범 답안과 비교해 보세요. 다른 방법으로 풀었어도 결과가 같으면 정답이에요.
다음 시간(Day 24)에는 `__str__`, `__eq__` 같은 **특수 메서드**를 배워요.
