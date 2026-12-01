# Day 03 — 반복문 (for / while)

> 예상 시간 **약 30분** (개념 10분 + 문제 20분)
> 난이도: ★★☆☆☆

## 오늘의 목표
- `for`와 `range()`로 정해진 횟수만큼 반복할 수 있다.
- `while`로 조건이 참인 동안 반복할 수 있다.
- 반복문 안에 `if`를 넣어 조건에 맞는 것만 세거나 더할 수 있다.
- `break`, `continue`의 쓰임새를 안다.

---

## 1. 개념 정리 (10분)

### for와 range
`range(a, b)`는 `a`부터 `b-1`까지의 숫자를 차례로 만들어 줘요. **끝 숫자는 포함되지 않아요.**
```python
for i in range(1, 4):
    print(i)          # 1, 2, 3

print(list(range(5)))         # [0, 1, 2, 3, 4]
print(list(range(2, 10, 3)))  # [2, 5, 8]  (세 번째 값은 간격)
```

### 누적하기 (합계·개수 세기)
반복문 바깥에 변수를 하나 만들고, 안에서 값을 계속 갱신해요.
```python
total = 0
for i in range(1, 6):
    total += i        # total = total + i
print(total)          # 15

count = 0
for i in range(1, 11):
    if i % 2 == 0:    # 조건에 맞을 때만 센다
        count += 1
print(count)          # 5
```

### 문자열도 반복할 수 있어요
```python
for ch in "abc":
    print(ch)         # a, b, c
```

### while: 조건이 참인 동안 반복
몇 번 반복할지 모를 때 써요. **조건이 언젠가 거짓이 되도록** 값을 바꿔 주지 않으면 무한 반복이에요!
```python
n = 5
while n > 0:
    print(n)          # 5, 4, 3, 2, 1
    n -= 1
```

### break와 continue
```python
for i in range(1, 10):
    if i == 3:
        continue      # 이번 회차만 건너뛰고 다음으로
    if i == 6:
        break         # 반복 자체를 끝냄
    print(i)          # 1, 2, 4, 5
```

---

## 2. 오늘의 문제 (20분)

`practice.py`를 열어 각 함수의 `pass`를 지우고 코드를 작성하세요.
다 쓰고 `practice.py`를 실행하면 문제별로 ✅ / ❌가 나와요.
**값을 `print`하지 말고 `return`으로 돌려주세요.**

### 1. `sum_to_n(n)` — 1부터 n까지의 합 (★)
0 이상의 정수 `n`을 받아 `1 + 2 + ... + n`을 돌려주세요. `n`이 `0`이면 `0`이에요.
```
sum_to_n(5)     → 15
sum_to_n(1)     → 1
sum_to_n(0)     → 0
sum_to_n(100)   → 5050
```
> 힌트: `range(1, n + 1)`로 `n`까지 포함시키세요.

### 2. `count_multiples(limit, k)` — 배수 세기 (★★)
`1`부터 `limit`까지(`limit` 포함)의 정수 중 `k`의 배수가 몇 개인지 돌려주세요. `k`는 1 이상이에요.
```
count_multiples(10, 3)   → 3     (3, 6, 9)
count_multiples(10, 5)   → 2     (5, 10)
count_multiples(4, 5)    → 0
```

### 3. `digit_sum(n)` — 각 자리 숫자의 합 (★★)
0 이상의 정수 `n`의 각 자리 숫자를 모두 더해서 돌려주세요. **`while`을 써 보세요.**
```
digit_sum(1234)   → 10     (1 + 2 + 3 + 4)
digit_sum(100)    → 1
digit_sum(0)      → 0
```
> 힌트: `n % 10`은 마지막 자리, `n // 10`은 마지막 자리를 뺀 나머지예요. `n`이 0이 될 때까지 반복하세요.

### 4. `fizzbuzz_list(n)` — 1부터 n까지 FizzBuzz (★★★) *(Day 02 복습)*
`1`부터 `n`까지 각 숫자에 대해 어제의 FizzBuzz 규칙을 적용한 **문자열 리스트**를 돌려주세요. `n`이 `0`이면 빈 리스트 `[]`예요.
- 3과 5의 배수 → `"FizzBuzz"`, 3의 배수 → `"Fizz"`, 5의 배수 → `"Buzz"`, 그 외 → 숫자 문자열
```
fizzbuzz_list(5)   → ["1", "2", "Fizz", "4", "Buzz"]
fizzbuzz_list(1)   → ["1"]
fizzbuzz_list(0)   → []
```
> 힌트: 빈 리스트 `result = []`를 만들고 `result.append(값)`으로 하나씩 추가하세요. 조건 검사 순서에 주의!

---

## 3. 다 풀었다면
`solution.py`에서 모범 답안과 비교해 보세요. 다른 방법으로 풀었어도 결과가 같으면 정답이에요.
