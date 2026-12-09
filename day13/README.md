# Day 13 — 정렬 (sorted / key)

> 예상 시간 **약 30분** (개념 10분 + 문제 20분)
> 난이도: ★★☆☆☆

## 오늘의 목표
- `sorted()` 와 `list.sort()` 의 차이를 알고 알맞게 쓸 수 있다.
- `reverse=True` 로 내림차순 정렬을 할 수 있다.
- `key=` 로 "무엇을 기준으로 줄 세울지" 정할 수 있고, 기준을 여러 개(튜플) 줄 수 있다.

---

## 1. 개념 정리 (10분)

### sorted() — 새 리스트를 만들어 돌려줘요
```python
nums = [3, 1, 2]
print(sorted(nums))      # [1, 2, 3]
print(nums)              # [3, 1, 2]   ← 원본은 그대로
print(sorted("cab"))     # ['a', 'b', 'c']   (문자열도, 튜플도, 딕셔너리 키도 가능)
```

### list.sort() — 원본을 직접 바꿔요
```python
nums = [3, 1, 2]
result = nums.sort()
print(nums)      # [1, 2, 3]
print(result)    # None   ← 돌려주는 값이 없어요! `x = x.sort()` 는 흔한 실수예요
```

### 내림차순 — reverse=True
```python
print(sorted([3, 1, 2], reverse=True))   # [3, 2, 1]
```

### key= — 정렬 기준 정하기
`key` 에 함수를 주면, 각 원소에 그 함수를 적용한 **결과를 기준으로** 줄 세워요. (원소 자체가 바뀌는 건 아니에요.)
```python
words = ["banana", "fig", "apple"]
print(sorted(words, key=len))                    # ['fig', 'apple', 'banana']  (글자 수 순)
print(sorted(words, key=lambda w: w[-1]))        # ['banana', 'apple', 'fig']  (마지막 글자 a, e, g 순)
```

딕셔너리 리스트는 어떤 값으로 줄 세울지 `key` 로 알려 줘요.
```python
students = [{"name": "민수", "score": 80}, {"name": "지연", "score": 95}]
print(sorted(students, key=lambda s: s["score"], reverse=True))
# [{'name': '지연', 'score': 95}, {'name': '민수', 'score': 80}]
```

### 안정 정렬 — 기준이 같으면 원래 순서 유지
```python
print(sorted(["bb", "aa", "c"], key=len))   # ['c', 'bb', 'aa']  ("bb" 가 "aa" 보다 앞이었으니 그대로)
```

### 기준이 여러 개 — 튜플로 주기
튜플은 앞 칸부터 비교하고, 같을 때만 다음 칸을 봐요.
```python
people = [("민수", 20), ("지연", 18), ("철수", 20)]
print(sorted(people, key=lambda p: (p[1], p[0])))
# [('지연', 18), ('민수', 20), ('철수', 20)]   ← 나이 오름차순, 같으면 이름순
```
숫자 기준만 **내림차순**으로 하고 싶으면 부호를 뒤집어요: `key=lambda p: (-p[1], p[0])` → 나이 큰 순, 같으면 이름순.

### 복습 — 딕셔너리 다루기 (Day 12)
`d[k] = d.get(k, 0) + 1` 로 개수를 셀 수 있고, `d.items()` 는 `(키, 값)` 쌍을 줘요. 정렬과 자주 함께 써요.

---

## 2. 오늘의 문제 (20분)

`practice.py`를 열어 각 함수의 `pass`를 지우고 코드를 작성하세요.
다 쓰고 `practice.py`를 실행하면 문제별로 ✅ / ❌가 나와요.
**값을 `print`하지 말고 `return`으로 돌려주세요.**

### 1. `sort_desc(nums)` — 큰 수부터 (★)
숫자 리스트 `nums`를 **큰 수부터** 정렬한 새 리스트를 돌려주세요.
```
sort_desc([3, 1, 2])        → [3, 2, 1]
sort_desc([5, 5, 1])        → [5, 5, 1]
sort_desc([-1, -5, 0])      → [0, -1, -5]
sort_desc([])               → []
```
> 힌트: `sorted(nums, reverse=True)`.

### 2. `sort_by_length(words)` — 글자 수 순 (★★)
단어 리스트 `words`를 **글자 수가 짧은 순**으로 정렬해 돌려주세요. 글자 수가 같으면 **원래 순서**를 유지해요.
```
sort_by_length(["apple", "fig", "kiwi", "a"])   → ["a", "fig", "kiwi", "apple"]
sort_by_length(["bb", "aa", "c"])               → ["c", "bb", "aa"]
sort_by_length(["ccc", "bb", "aaa"])            → ["bb", "ccc", "aaa"]
sort_by_length([])                              → []
```
> 힌트: `key=len`. 안정 정렬이라 같은 길이는 저절로 원래 순서가 유지돼요.

### 3. `rank_names(students)` — 성적 순위 (★★) *(Day 12 복습)*
`{"name": 이름, "score": 점수}` 딕셔너리들의 리스트 `students`를 받아, **점수가 높은 순**으로 **이름만** 리스트로 돌려주세요. 점수가 같으면 **이름 순**(가나다/ABC)이에요.
```
rank_names([{"name": "민수", "score": 80}, {"name": "지연", "score": 95}, {"name": "철수", "score": 80}])
    → ["지연", "민수", "철수"]
rank_names([{"name": "b", "score": 1}, {"name": "a", "score": 1}])   → ["a", "b"]
rank_names([{"name": "민수", "score": 70}])                           → ["민수"]
rank_names([])                                                        → []
```
> 힌트: `key=lambda s: (-s["score"], s["name"])` 로 정렬한 뒤 이름만 뽑아요.

### 4. `top_words(text, n)` — 많이 나온 단어 (★★★)
공백으로 나뉜 문장 `text` 에서 **많이 나온 단어 순으로 `n`개**를 리스트로 돌려주세요. 횟수가 같으면 **사전순**이에요. 서로 다른 단어가 `n`개보다 적으면 있는 만큼만 돌려줘요.
```
top_words("a b a c b a", 2)   → ["a", "b"]      (a 3번, b 2번, c 1번)
top_words("x y z", 2)         → ["x", "y"]      (모두 1번 → 사전순)
top_words("b a b a", 1)       → ["a"]           (둘 다 2번 → 사전순으로 a)
top_words("a a b", 5)         → ["a", "b"]
top_words("", 3)              → []
```
> 힌트: `text.split()` 으로 단어를 나누고, 딕셔너리로 개수를 센 다음, `sorted(counts, key=lambda w: (-counts[w], w))[:n]`.

---

## 3. 다 풀었다면
`solution.py`에서 모범 답안과 비교해 보세요. 다른 방법으로 풀었어도 결과가 같으면 정답이에요.
다음 시간(Day 14)에는 지금까지(Day 8~13) 배운 것을 종합 복습합니다.
