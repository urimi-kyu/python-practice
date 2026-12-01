# Day 05 — 리스트 기초

> 예상 시간 **약 30분** (개념 10분 + 문제 20분)
> 난이도: ★★☆☆☆

## 오늘의 목표
- 리스트를 만들고, 인덱스로 값을 읽고 바꿀 수 있다.
- `append`, `insert`, `pop`, `remove`로 원소를 넣고 뺄 수 있다.
- `len`, `sum`, `min`, `max`, `in`을 쓸 수 있다.
- 리스트를 복사할 때 `b = a`와 `a.copy()`가 어떻게 다른지 안다.

---

## 1. 개념 정리 (10분)

### 만들기, 읽기, 바꾸기
```python
nums = [10, 20, 30]
print(nums[0])       # 10   (0번부터 시작)
print(nums[-1])      # 30   (뒤에서 첫 번째)
nums[1] = 99         # 문자열과 달리 리스트는 바꿀 수 있어요(가변)
print(nums)          # [10, 99, 30]
print(len(nums))     # 3
```

### 넣고 빼기
```python
a = [1, 2, 3]
a.append(4)          # 맨 뒤에 추가      → [1, 2, 3, 4]
a.insert(0, 100)     # 0번 자리에 끼워 넣기 → [100, 1, 2, 3, 4]
a.pop()              # 맨 뒤를 꺼내 돌려줌 (4)  → [100, 1, 2, 3]
a.pop(0)             # 0번을 꺼냄 (100)         → [1, 2, 3]
a.remove(2)          # 값이 2인 첫 원소를 삭제   → [1, 3]
```
`remove`는 값이 없으면 오류(`ValueError`)가 나요. 먼저 `in`으로 확인하세요.

### 한 번에 계산하기
```python
scores = [70, 85, 90]
print(sum(scores))             # 245
print(min(scores), max(scores))  # 70 90
print(85 in scores)            # True
print(sum(scores) / len(scores)) # 81.666...
```

### 훑어보기
```python
for n in [3, 5, 7]:
    print(n * 2)

for i in range(len(nums)):      # 인덱스가 필요할 때
    print(i, nums[i])
```

### 복사 주의!
```python
a = [1, 2, 3]
b = a            # 같은 리스트를 가리키는 '이름표'만 하나 더 붙인 것
b.append(4)
print(a)         # [1, 2, 3, 4]  ← a도 바뀌었어요!

c = a.copy()     # 진짜 복사본
c.append(5)
print(a)         # [1, 2, 3, 4]  ← a는 그대로
```
함수 안에서 인자로 받은 리스트를 바꾸면 **밖의 원본도 바뀌어요.** 원본을 지키고 싶으면 먼저 `.copy()` 하세요.

### 문자열 ↔ 리스트
```python
words = "I love python".split()   # ["I", "love", "python"]
print(len(words[2]))               # 6
```

---

## 2. 오늘의 문제 (20분)

`practice.py`를 열어 각 함수의 `pass`를 지우고 코드를 작성하세요.
다 쓰고 `practice.py`를 실행하면 문제별로 ✅ / ❌가 나와요.
**값을 `print`하지 말고 `return`으로 돌려주세요.**

### 1. `swap_ends(nums)` — 처음과 끝 바꾸기 (★)
리스트 `nums`의 **첫 원소와 마지막 원소를 서로 바꾼 새 리스트**를 돌려주세요. 원본 `nums`는 바꾸지 마세요. 원소가 0개나 1개면 그대로 같은 내용을 돌려주면 돼요.
```
swap_ends([1, 2, 3])      → [3, 2, 1]
swap_ends([1, 2, 3, 4])   → [4, 2, 3, 1]
swap_ends([5])            → [5]
swap_ends([])             → []
```
> 힌트: `result = nums.copy()`로 복사한 뒤, `result[0]`과 `result[-1]`을 바꾸세요. 파이썬에서는 `a, b = b, a`로 두 값을 한 번에 바꿀 수 있어요.

### 2. `remove_duplicates(nums)` — 중복 제거 (★★)
`nums`에서 **중복을 없애고, 처음 나온 순서는 유지한** 새 리스트를 돌려주세요.
```
remove_duplicates([1, 2, 2, 3, 1])     → [1, 2, 3]
remove_duplicates([5, 5, 5])           → [5]
remove_duplicates(["a", "b", "a"])     → ["a", "b"]
remove_duplicates([])                  → []
```
> 힌트: 빈 리스트 `result`를 만들고, `nums`를 훑으면서 `n not in result`일 때만 `append` 하세요.

### 3. `second_largest(nums)` — 두 번째로 큰 값 (★★)
`nums`에서 **서로 다른 값 중 두 번째로 큰 값**을 돌려주세요. 서로 다른 값이 2개 미만이면 `None`을 돌려주세요.
```
second_largest([3, 1, 4, 1, 5])    → 4
second_largest([7, 7, 6])          → 6     (7이 두 개여도 7은 한 번만 셈)
second_largest([5, 5, 5])          → None
second_largest([1])                → None
```
> 힌트: 중복을 먼저 없애고(2번 문제처럼) 길이가 2 미만이면 `None`. 아니면 `max`로 가장 큰 값을 `remove` 한 뒤 다시 `max`를 구하세요. 원본이 바뀌지 않게 주의!

### 4. `longest_word(sentence)` — 가장 긴 단어 (★★★) *(Day 04 복습)*
문장 `sentence`에서 **가장 긴 단어**를 돌려주세요. 길이가 같으면 **먼저 나온 단어**를 돌려주고, 단어가 하나도 없으면 빈 문자열 `""`을 돌려주세요. 단어 사이 공백은 몇 개여도 돼요.
```
longest_word("I love programming")   → "programming"
longest_word("cat dog")              → "cat"
longest_word("  hi   there  ")       → "there"
longest_word("")                     → ""
```
> 힌트: `split()`으로 단어 리스트를 만든 뒤, 지금까지 가장 긴 단어를 변수에 들고 훑으세요. **더 길 때만**(`>`) 바꾸면 길이가 같을 때 먼저 나온 단어가 남아요.

---

## 3. 다 풀었다면
`solution.py`에서 모범 답안과 비교해 보세요. 다른 방법으로 풀었어도 결과가 같으면 정답이에요.
