# Day 23 연습 — 문제 설명은 README.md 를 보세요.
# 각 클래스/함수의 `pass`를 지우고 코드를 작성한 뒤, 이 파일을 실행하면 채점 결과가 나옵니다.


class Animal:
    """1. 동물: Animal(name), speak() → '...', intro() → '이름: 소리'"""
    def __init__(self,name):
        self.name = name
    def speak(self):
        return "..."
    def intro(self):
        return f"{self.name}: {self.speak()}"


class Dog(Animal):
    """1. Animal 을 물려받고 speak() → '멍멍' (class Dog(Animal): 로 바꿔서 쓰세요)"""
    def __init__(self, name):
        super().__init__(name)
    def speak(self):
        return "멍멍"


class Cat(Animal):
    """1. Animal 을 물려받고 speak() → '야옹' (class Cat(Animal): 로 바꿔서 쓰세요)"""
    def __init__(self, name):
        super().__init__(name)
    def speak(self):
        return "야옹"


class Employee:
    """2. 직원: Employee(name, salary), pay() → salary"""
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary
    def pay(self):
        return self.salary


class Manager(Employee):
    """2. Employee 를 물려받는 매니저: Manager(name, salary, bonus), pay() → 월급 + 보너스"""
    def __init__(self, name, salary,bonus):
        super().__init__(name, salary)
        self.bonus = bonus
    def pay(self):
        return super().pay() + self.bonus


# 3번에서 부모로 쓰는 클래스예요. (완성되어 있으니 고치지 마세요)
class Account:
    def __init__(self, balance=0):
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            return False
        self.balance += amount
        return True

    def withdraw(self, amount):
        if amount <= 0 or amount > self.balance:
            return False
        self.balance -= amount
        return True


class LimitedAccount(Account):
    """3. Account 를 물려받는 한도 통장: LimitedAccount(balance, limit), withdraw 에서 limit 초과면 False"""
    def __init__(self, balance=0, limit = 0):
        super().__init__(balance)
        self.limit = limit

    def withdraw(self,amount):
        if amount > self.limit:
            return False
        else:
            return super().withdraw(amount)


def payroll(staff):
    """4. Employee/Manager 리스트를 지급액 큰 순으로 '이름: 금액원' (매니저는 '이름(매니저): 금액원') 리스트로"""
    answer = sorted(staff,key = lambda X: -X.pay())
    k = []
    for person in answer:
        if isinstance(person,Manager):
            k.append(f"{person.name}(매니저): {person.pay()}원")
        else:
            k.append(f"{person.name}: {person.pay()}원")
    return k



# ---------------- 채점 (아래는 고치지 않아도 됩니다) ----------------
# 클래스는 아래 도우미 함수가 객체를 만들고 메서드를 호출해 본 뒤, 결과를 비교해요.
def run_animal(kind, name):
    cls = {"animal": Animal, "dog": Dog, "cat": Cat}[kind]
    a = cls(name)
    return (a.name, a.speak(), a.intro())


def run_pay(kind, args):
    obj = Employee(*args) if kind == "e" else Manager(*args)
    return (obj.name, obj.pay())


def run_limited(balance, limit, ops):
    a = LimitedAccount(balance, limit)
    results = []
    for kind, amount in ops:
        results.append(a.deposit(amount) if kind == "d" else a.withdraw(amount))
    return (results, a.balance)


def run_payroll(specs):
    staff = []
    for spec in specs:
        if spec[0] == "e":
            staff.append(Employee(*spec[1:]))
        else:
            staff.append(Manager(*spec[1:]))
    return payroll(staff)


CASES = [
    (
        "1. Animal / Dog / Cat",
        run_animal,
        [
            (("animal", "동물"), ("동물", "...", "동물: ...")),
            (("dog", "바둑이"), ("바둑이", "멍멍", "바둑이: 멍멍")),
            (("cat", "나비"), ("나비", "야옹", "나비: 야옹")),
        ],
    ),
    (
        "2. Employee / Manager",
        run_pay,
        [
            (("e", ("철수", 3000000)), ("철수", 3000000)),
            (("m", ("영희", 4000000, 500000)), ("영희", 4500000)),
            (("m", ("민수", 1000, 0)), ("민수", 1000)),
            (("e", ("지수", 0)), ("지수", 0)),
        ],
    ),
    (
        "3. LimitedAccount",
        run_limited,
        [
            ((1000, 300, [("w", 500), ("w", 300), ("d", 100), ("w", 2000)]), ([False, True, True, False], 800)),
            ((100, 500, [("w", 150), ("w", 100)]), ([False, True], 0)),
            ((50, 10, [("w", 0), ("w", -3), ("w", 10), ("w", 11)]), ([False, False, True, False], 40)),
            ((0, 100, [("d", -5), ("d", 20)]), ([False, True], 20)),
        ],
    ),
    (
        "4. payroll",
        run_payroll,
        [
            (
                ([("e", "철수", 3000000), ("m", "영희", 4000000, 500000), ("e", "민수", 3000000)],),
                ["영희(매니저): 4500000원", "철수: 3000000원", "민수: 3000000원"],
            ),
            (([],), []),
            (([("e", "a", 100)],), ["a: 100원"]),
            (
                ([("m", "x", 100, 50), ("e", "y", 150), ("m", "z", 10, 0)],),
                ["x(매니저): 150원", "y: 150원", "z(매니저): 10원"],
            ),
        ],
    ),
]


def run():
    passed_all = 0
    for title, func, cases in CASES:
        failures = []
        for args, expected in cases:
            try:
                got = func(*args)
            except Exception as error:  # 오류가 나도 다음 문제를 계속 채점
                got = f"오류: {error!r}"
            if got != expected:
                failures.append((args, expected, got))
        if failures:
            print(f"❌ {title}")
            for args, expected, got in failures:
                print(f"    입력 {args} → 기대 {expected!r}, 결과 {got!r}")
        else:
            print(f"✅ {title}")
            passed_all += 1
    print(f"\n{passed_all}/{len(CASES)} 문제 통과")


if __name__ == "__main__":
    run()
