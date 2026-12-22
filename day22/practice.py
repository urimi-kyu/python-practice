# Day 22 연습 — 문제 설명은 README.md 를 보세요.
# 각 클래스/함수의 `pass`를 지우고 코드를 작성한 뒤, 이 파일을 실행하면 채점 결과가 나옵니다.


class Clicker:
    """1. 클릭 카운터: Clicker(start=0), click(n=1), reset(), 속성 value"""
    def __init__(self,start = 0):
            self.start = start
            self.value = start

    def click(self, n=1):
            self.value += n

    def reset(self):
            self.value = self.start

class Rectangle:
    """2. 직사각형: Rectangle(width, height), area(), perimeter(), is_square()"""
    def __init__(self,width,height):
        self.width = width
        self.height = height
    def area(self):
        return self.width * self.height
    def perimeter(self):
        return 2 * (self.width + self.height)
    def is_square(self):
        if self.width == self.height:
            return True
        else:
            return False
        


class BankAccount:
    """3. 통장: BankAccount(balance=0), deposit(amount), withdraw(amount), 속성 balance"""
    def __init__(self,balance = 0):
        self.balance = balance
    def deposit(self,amount):
        if amount > 0:
            self.balance += amount
            return True
        else:
            return False
    def withdraw(self, amount):
        if 0< amount <= self.balance:
            self.balance -= amount
            return True
        else:
            return False


class Student:
    """4. 학생: Student(name, score), describe() → '이름: 점수점'"""
    def __init__(self,name,score):
        self.name = name
        self.score = score
    def describe(self):
        return f"{self.name}: {self.score}점"


def best_students(lines):
    """4. '이름,점수' 줄들에서 Student 를 만들어 점수 높은 순 describe() 리스트로 (잘못된 줄은 건너뜀)"""
    answer = []
    for line in lines:
        try:
            name,score = line.split(",")
            answer.append(Student(name,int(score)))
        except:
            continue
    answer = sorted(answer,key = lambda X: -X.score)
    return [s.describe() for s in answer]


# ---------------- 채점 (아래는 고치지 않아도 됩니다) ----------------
# 클래스는 아래 도우미 함수가 객체를 만들고 메서드를 호출해 본 뒤, 결과를 비교해요.
def run_clicker(start, ops):
    c = Clicker() if start is None else Clicker(start)
    for op in ops:
        if op == "reset":
            c.reset()
        elif op is None:
            c.click()
        else:
            c.click(op)
    return c.value


def run_rectangle(w, h):
    r = Rectangle(w, h)
    return (r.area(), r.perimeter(), r.is_square())


def run_account(initial, ops):
    a = BankAccount(initial)
    results = []
    for kind, amount in ops:
        results.append(a.deposit(amount) if kind == "d" else a.withdraw(amount))
    return (results, a.balance)


CASES = [
    (
        "1. Clicker",
        run_clicker,
        [
            ((None, [None, 3]), 4),
            ((10, [5, "reset"]), 10),
            ((0, [None, 3, 2]), 6),
            ((5, []), 5),
            ((7, [1, "reset", 2]), 9),
        ],
    ),
    (
        "2. Rectangle",
        run_rectangle,
        [
            ((3, 4), (12, 14, False)),
            ((5, 5), (25, 20, True)),
            ((1, 1), (1, 4, True)),
            ((10, 2), (20, 24, False)),
        ],
    ),
    (
        "3. BankAccount",
        run_account,
        [
            ((100, [("w", 30), ("w", 100), ("d", 50), ("w", 120)]), ([True, False, True, True], 0)),
            ((0, [("d", -5), ("d", 0), ("d", 10)]), ([False, False, True], 10)),
            ((50, [("w", 0), ("w", 50)]), ([False, True], 0)),
            ((0, []), ([], 0)),
        ],
    ),
    (
        "4. Student / best_students",
        best_students,
        [
            (
                (["철수,80", "영희,95", "민수,abc", "", "지수,95", "솔", "하나,70"],),
                ["영희: 95점", "지수: 95점", "철수: 80점", "하나: 70점"],
            ),
            ((["a,1"],), ["a: 1점"]),
            (([],), []),
            ((["a,x", "b", "c,1,2"],), []),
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
