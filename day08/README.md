# Day 08 — 튜플 · 딕셔너리 · 집합

> 예상 시간 **약 30분** (개념 10분 + 문제 20분)
> 난이도: ★★☆☆☆

## 오늘의 목표
- 튜플로 값을 묶고 풀어서(언패킹) 쓸 수 있다.
- 딕셔너리에 값을 넣고, 꺼내고, 세는 패턴을 쓸 수 있다.
- 집합으로 중복 제거와 공통 원소 찾기를 할 수 있다.

---

## 1. 개념 정리 (10분)

### 튜플 (tuple) — 바꿀 수 없는 묶음
```python
point = (3, 5)
print(point[0])        # 3
x, y = point           # 언패킹: x=3, y=5
a, b = 1, 2
a, b = b, a            # 두 값 맞바꾸기 → a=2, b=1
# point[0] = 9         # ❌ 오류! 튜플은 수정할 수 없어요
```
함수가 값을 **여러 개 돌려줄 때**도 튜플을 씁니다. `return lo, hi` 는 `(lo, hi)` 와 같아요.

### 딕셔너리 (dict) — 이름표(key)로 값(value)을 찾기
```python
ages = {"민수": 20, "지아": 22}
print(ages["민수"])            # 20
ages["하준"] = 19              # 새 항목 추가 (이미 있으면 값이 바뀜)
print("지아" in ages)          # True  (key가 있는지 검사)
print(ages.get("없는이름", 0)) # 0     (없으면 기본값, 오류 안 남)
for name, age in ages.items(): # key와 value를 같이 꺼내기
    print(name, age)
```
> 없는 key를 `ages["없는이름"]` 로 꺼내면 `KeyError`가 나요. 있는지 모를 땐 `in` 이나 `.get()` 을 쓰세요.

**세기 패턴** — 각 항목이 몇 번 나왔는지:
```python
counts = {}
for ch in "banana":
    counts[ch] = counts.get(ch, 0) + 1
print(counts)      # {'b': 1, 'a': 3, 'n': 2}
```

**묶기 패턴** — 같은 key끼리 리스트에 모으기:
```python
groups = {}
for w in ["apple", "bear", "ant"]:
    first = w[0]
    if first not in groups:
        groups[first] = []
    groups[first].append(w)
print(groups)      # {'a': ['apple', 'ant'], 'b': ['bear']}
```

### 집합 (set) — 중복 없는 모음
```python
s = {1, 2, 2, 3}           # {1, 2, 3}  (중복은 자동으로 사라짐)
t = set([3, 4, 4])         # 리스트 → 집합: {3, 4}
print(s & t)               # {3}           교집합 (둘 다에 있는 것)
print(s | t)               # {1, 2, 3, 4}  합집합
print(s - t)               # {1, 2}        차집합 (s에만 있는 것)
print(2 in s)              # True          (리스트보다 검사가 빨라요)
print(sorted(s & t))       # [3]           집합은 순서가 없으니 보기 좋게 하려면 sorted()
```
> 빈 집합은 `set()` 으로 만들어요. `{}` 는 빈 **딕셔너리**예요.

---

## 2. 오늘의 문제 (20분)

`practice.py`를 열어 각 함수의 `pass`를 지우고 코드를 작성하세요.
다 쓰고 `practice.py`를 실행하면 문제별로 ✅ / ❌가 나와요.
**값을 `print`하지 말고 `return`으로 돌려주세요.**

### 1. `min_max(nums)` — 최솟값과 최댓값 (★)
숫자가 하나 이상 들어 있는 리스트 `nums`에서 최솟값과 최댓값을 **튜플 `(최솟값, 최댓값)`** 으로 돌려주세요.
```
min_max([3, 1, 4, 1, 5])   → (1, 5)
min_max([7])               → (7, 7)
min_max([-2, -9, 0])       → (-9, 0)
```
> 힌트: `min()`, `max()` 를 쓰면 한 줄이에요. `return a, b` 로 튜플을 돌려줄 수 있어요.

### 2. `word_count(sentence)` — 단어 세기 (★★) *(Day 04 복습)*
문장을 공백 기준으로 나눠, **소문자로 바꾼 단어 → 나온 횟수** 딕셔너리를 돌려주세요. 공백이 여러 개이거나 양끝에 있어도 괜찮아야 해요.
```
word_count("the cat and The dog")   → {'the': 2, 'cat': 1, 'and': 1, 'dog': 1}
word_count("  Hi   hi ")            → {'hi': 2}
word_count("")                      → {}
```
> 힌트: `sentence.lower().split()` 으로 단어 리스트를 만든 뒤, 위의 "세기 패턴"을 쓰세요.

### 3. `common_items(a, b)` — 공통 원소 (★★)
두 리스트 `a`, `b`에 **둘 다 들어 있는** 값을 중복 없이 **오름차순 리스트**로 돌려주세요.
```
common_items([1, 2, 2, 3], [2, 3, 3, 4])   → [2, 3]
common_items([5, 6], [7, 8])               → []
common_items([], [1, 2])                   → []
common_items(["b", "a"], ["a", "c", "b"])  → ['a', 'b']
```
> 힌트: `set(a) & set(b)` 로 교집합을 구한 뒤 `sorted()` 로 리스트로 만드세요.

### 4. `group_by_length(words)` — 길이별로 묶기 (★★★)
단어 리스트 `words`를 **글자 수 → 그 길이의 단어 리스트** 딕셔너리로 묶어 돌려주세요. 각 리스트 안의 단어는 **원래 나온 순서**를 지켜요. 같은 단어가 여러 번 나오면 그만큼 들어가요.
```
group_by_length(["a", "bb", "c", "dd", "eee"])   → {1: ['a', 'c'], 2: ['bb', 'dd'], 3: ['eee']}
group_by_length(["hi", "hi"])                    → {2: ['hi', 'hi']}
group_by_length([])                              → {}
```
> 힌트: 위의 "묶기 패턴"에서 key만 `w[0]` 대신 `len(w)` 로 바꾸면 돼요.

---

## 3. 다 풀었다면
`solution.py`에서 모범 답안과 비교해 보세요. 다른 방법으로 풀었어도 결과가 같으면 정답이에요.
다음 시간(Day 09)에는 함수(인자, 반환값, 기본값)를 배웁니다.
