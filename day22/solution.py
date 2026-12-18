# Day 22 모범 답안


class Clicker:
    def __init__(self, start=0):
        self.start = start
        self.value = start

    def click(self, n=1):
        self.value += n

    def reset(self):
        self.value = self.start


class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

    def is_square(self):
        return self.width == self.height


class BankAccount:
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


class Student:
    def __init__(self, name, score):
        self.name = name
        self.score = score

    def describe(self):
        return f"{self.name}: {self.score}점"


def best_students(lines):
    students = []
    for line in lines:
        parts = line.split(",")
        if len(parts) != 2:
            continue
        try:
            students.append(Student(parts[0], int(parts[1])))
        except ValueError:
            continue
    students.sort(key=lambda s: -s.score)
    return [s.describe() for s in students]
