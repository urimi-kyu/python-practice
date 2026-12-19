# Day 23 모범 답안


class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "..."

    def intro(self):
        return f"{self.name}: {self.speak()}"


class Dog(Animal):
    def speak(self):
        return "멍멍"


class Cat(Animal):
    def speak(self):
        return "야옹"


class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def pay(self):
        return self.salary


class Manager(Employee):
    def __init__(self, name, salary, bonus):
        super().__init__(name, salary)
        self.bonus = bonus

    def pay(self):
        return super().pay() + self.bonus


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
    def __init__(self, balance, limit):
        super().__init__(balance)
        self.limit = limit

    def withdraw(self, amount):
        if amount > self.limit:
            return False
        return super().withdraw(amount)


def payroll(staff):
    result = []
    for p in sorted(staff, key=lambda p: -p.pay()):
        label = f"{p.name}(매니저)" if isinstance(p, Manager) else p.name
        result.append(f"{label}: {p.pay()}원")
    return result
