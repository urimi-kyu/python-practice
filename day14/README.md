# Day 14 — 종합 복습 (Day 08~13)

> 예상 시간 **약 30분** (개념 10분 + 문제 20분)
> 난이도: ★★☆☆☆

## 오늘의 목표
- 이번 주에 배운 튜플·딕셔너리·집합, 함수(기본값), 슬라이싱, 컴프리헨션, 중첩 자료구조, 정렬을 한 번에 섞어서 써 본다.
- "개수 세기 → 정렬 → 잘라서 돌려주기" 흐름을 자유롭게 쓸 수 있다.

---

## 1. 개념 정리 (10분)

새로운 문법은 없어요. 이번 주에 배운 도구를 한 장으로 다시 모아 봅니다.

### 튜플 · 딕셔너리 · 집합 (Day 08)
```python
def min_max(nums):
    return min(nums), max(nums)      # 튜플로 두 값을 한꺼번에 돌려줘요

low, high = min_max([3, 1, 2])       # 언패킹: low=1, high=3

counts = {}
for w in ["a", "b", "a"]:
    counts[w] = counts.get(w, 0) + 1   # {'a': 2, 'b': 1}

print(set([1, 2, 2, 3]))             # {1, 2, 3}  (중복 제거, 순서 없음)
```

### 함수 — 기본값 (Day 09)
```python
def top(nums, n=3):                  # n 을 안 주면 3
    ...
top([5, 1, 9])        # n=3
top([5, 1, 9], 2)     # n=2
```

### 슬라이싱 · 컴프리헨션 (Day 10·11)
```python
nums = [5, 1, 9, 7]
print(nums[:2])                              # [5, 1]  (앞 2개)
print(nums[-2:])                             # [9, 7]  (뒤 2개)
print([x * x for x in nums if x % 2 == 1])   # [25, 1, 81, 49]  (홀수의 제곱)
```

### 중첩 자료구조 (Day 12)
```python
items = [{"name": "A", "tags": ["red", "big"]}, {"name": "B", "tags": ["red"]}]
for item in items:
    for tag in item["tags"]:      # 리스트 안 딕셔너리 안 리스트
        print(item["name"], tag)
```
그룹 묶기: `groups.setdefault(키, []).append(값)` 또는 `if 키 not in groups: groups[키] = []`.

### 정렬 (Day 13)
```python
counts = {"a": 3, "b": 2, "c": 3}
print(sorted(counts, key=lambda k: (-counts[k], k)))   # ['a', 'c', 'b']  (많은 순, 같으면 이름순)
```

### 패턴 정리
| 하고 싶은 일 | 패턴 |
|---|---|
| 조건에 맞는 것만 변환해서 모으기 | `[f(x) for x in data if 조건]` |
| 개수 세기 | `d[k] = d.get(k, 0) + 1` |
| 한 번만 세고 싶을 때 (중복 무시) | `set(...)` 으로 먼저 중복 제거 |
| 상위 n개 | `sorted(..., key=...)[:n]` |

---

## 2. 오늘의 문제 (20분)

`practice.py`를 열어 각 함수의 `pass`를 지우고 코드를 작성하세요.
다 쓰고 `practice.py`를 실행하면 문제별로 ✅ / ❌가 나와요.
**값을 `print`하지 말고 `return`으로 돌려주세요.**

### 1. `split_even_odd(nums)` — 짝수와 홀수로 나누기 (★) *(Day 08·11 복습)*
정수 리스트 `nums`에서 **짝수 리스트**와 **홀수 리스트**를 만들어, `(짝수들, 홀수들)` **튜플**로 돌려주세요. 원래 순서를 유지해요.
```
split_even_odd([1, 2, 3, 4, 5])   → ([2, 4], [1, 3, 5])
split_even_odd([2, 4])            → ([2, 4], [])
split_even_odd([-1, 0])           → ([0], [-1])
split_even_odd([])                → ([], [])
```
> 힌트: 컴프리헨션 두 개를 만들어 `return evens, odds`. 음수도 `x % 2 == 0` 으로 짝수 판별이 돼요.

### 2. `top_scores(scores, n=3)` — 높은 점수 n개 (★★) *(Day 09·10·13 복습)*
점수 리스트 `scores`에서 **큰 순서로 `n`개**를 리스트로 돌려주세요. `n`을 주지 않으면 3개예요. 점수가 `n`개보다 적으면 있는 만큼만, 같은 점수가 여러 번 있으면 그대로 모두 세요.
```
top_scores([5, 1, 9, 7])         → [9, 7, 5]
top_scores([5, 1, 9, 7], 2)      → [9, 7]
top_scores([5, 5, 5, 5])         → [5, 5, 5]
top_scores([3, 1])               → [3, 1]
top_scores([])                   → []
```
> 힌트: `sorted(scores, reverse=True)[:n]`. 슬라이싱은 범위를 넘어가도 오류가 나지 않아요.

### 3. `group_by_initial(words)` — 첫 글자별로 묶기 (★★) *(Day 12·13 복습)*
단어 리스트 `words`를 **첫 글자**를 키로 하는 딕셔너리로 묶어 주세요. 각 키의 값은 그 글자로 시작하는 단어들을 **사전순으로 정렬한 리스트**예요. (단어는 모두 비어 있지 않고 소문자예요.)
```
group_by_initial(["banana", "apple", "avocado"])   → {"b": ["banana"], "a": ["apple", "avocado"]}
group_by_initial(["b", "a", "b"])                  → {"b": ["b", "b"], "a": ["a"]}
group_by_initial(["kiwi"])                         → {"k": ["kiwi"]}
group_by_initial([])                               → {}
```
> 힌트: 먼저 `for word in words:` 로 `word[0]` 별로 리스트에 모으고, 마지막에 각 리스트를 `sort()` 하세요. 또는 처음부터 `sorted(words)` 로 정렬해 두고 모으면 끝나고 나서 따로 정렬할 필요가 없어요.

### 4. `popular_tags(items, min_count=2)` — 인기 태그 (★★★)
상품 리스트 `items`의 각 원소는 `{"name": 이름, "tags": [태그, ...]}` 모양이에요. **서로 다른 상품 `min_count`개 이상**에 붙은 태그를 모아, **많이 붙은 순**(같으면 태그 이름 사전순)으로 리스트를 돌려주세요. `min_count`의 기본값은 2예요.
한 상품 안에서 같은 태그가 여러 번 적혀 있어도 그 상품에서는 **한 번**으로 세요.
```
items = [
    {"name": "A", "tags": ["red", "big"]},
    {"name": "B", "tags": ["red", "small"]},
    {"name": "C", "tags": ["big", "red", "red"]},
]
popular_tags(items)                  → ["red", "big"]            (red 3개 상품, big 2개 상품, small 1개 상품)
popular_tags(items, 3)               → ["red"]
popular_tags(items, 1)               → ["red", "big", "small"]
popular_tags([{"name": "X", "tags": ["b", "a"]}], 1)   → ["a", "b"]    (둘 다 1개 → 사전순)
popular_tags([], 1)                  → []
```
> 힌트: 상품마다 `set(item["tags"])` 로 중복을 없앤 뒤, 그 태그들을 `counts[tag] = counts.get(tag, 0) + 1` 로 센 다음, `min_count` 이상인 것만 `sorted(..., key=lambda t: (-counts[t], t))` 로 정렬하세요.

---

## 3. 다 풀었다면
`solution.py`에서 모범 답안과 비교해 보세요. 다른 방법으로 풀었어도 결과가 같으면 정답이에요.
다음 시간(Day 15)부터는 재귀의 기초를 배웁니다.
