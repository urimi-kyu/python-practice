# Day 06 — 내림차순·역순 정렬, 딕셔너리 정렬, enumerate·zip

> 예상 시간 **약 30분** (개념 10분 + 문제 20분)
> 난이도: ★★☆☆☆
> 이번 주 알고리즘 유형: **입출력·정렬·문자열** (백준 1302 베스트셀러, 2108 통계학을 풀기 전 준비운동)

## 오늘의 목표
- 숫자는 `-`, 문자열은 **두 번 정렬**로 "기준마다 오름차순/내림차순이 다른" 정렬을 한다.
- 딕셔너리를 `items()`로 꺼내 값 기준으로 정렬하고, `max(d, key=d.get)`로 최댓값의 키를 찾는다.
- `enumerate`와 `zip`으로 인덱스·두 리스트를 깔끔하게 다룬다.

---

## 1. 개념 정리 (10분)

### 내림차순 정렬 세 가지
```python
nums = [3, 1, 4, 1, 5]
sorted(nums, reverse=True)         # [5, 4, 3, 1, 1]   새 리스트
sorted(nums, key=lambda x: -x)     # [5, 4, 3, 1, 1]   숫자는 -를 붙여도 같아요
nums.sort(reverse=True)            # nums 자체가 바뀌고, 돌려주는 값은 None
```
- `sorted(...)`는 새 리스트를 돌려주고, `리스트.sort()`는 **그 리스트를 직접 바꾸고 `None`을 돌려줘요.** `nums = nums.sort()`라고 쓰면 `nums`가 `None`이 돼요.

### 기준마다 방향이 다를 때
숫자 기준은 `-`만 붙이면 돼요. 점수는 내림차순, 이름은 오름차순이라면:
```python
people = [("bob", 90), ("amy", 90), ("cat", 80)]
sorted(people, key=lambda p: (-p[1], p[0]))
# [('amy', 90), ('bob', 90), ('cat', 80)]
```
그런데 **문자열에는 `-`를 붙일 수 없어요**(`-"bob"`은 오류). 점수는 내림차순, 이름도 **역순(Z→A)** 이라면 **두 번 정렬**해요. 정렬은 **안정 정렬**(Day 02)이라서, 나중에 하는 정렬이 같은 값끼리의 앞선 순서를 지켜 줘요.
```python
result = sorted(people, key=lambda p: p[0], reverse=True)   # 1) 보조 기준(이름 역순)을 먼저
result.sort(key=lambda p: -p[1])                            # 2) 주 기준(점수 내림차순)을 나중에
# [('bob', 90), ('amy', 90), ('cat', 80)]
```
> 외우는 법: **덜 중요한 기준부터 먼저, 가장 중요한 기준을 마지막에** 정렬해요.

### 딕셔너리 정렬과 최댓값
```python
count = {"b": 2, "a": 2, "c": 5}
sorted(count)                                           # ['a', 'b', 'c']              키만 정렬
sorted(count.items())                                   # [('a', 2), ('b', 2), ('c', 5)]   (키, 값) 쌍을 키 순으로
sorted(count.items(), key=lambda kv: (-kv[1], kv[0]))   # [('c', 5), ('a', 2), ('b', 2)]   값 내림차순, 같으면 키 오름차순
max(count, key=count.get)                               # 'c'     값이 가장 큰 키
max(count.values())                                     # 5       가장 큰 값
```
- `count.items()`의 원소는 `(키, 값)` 튜플이라, `kv[0]`이 키, `kv[1]`이 값이에요.
- `max(count)`만 쓰면 **키**끼리 비교해요. 값 기준이면 `key=count.get`을 꼭 붙여요.

### enumerate와 zip
```python
for i, ch in enumerate("abc", 1):       # 1부터 번호 붙이기 (생략하면 0부터)
    print(i, ch)                        # 1 a / 2 b / 3 c

names = ["amy", "bob", "cat"]
scores = [90, 80]
list(zip(names, scores))                # [('amy', 90), ('bob', 80)]   짧은 쪽에서 끊겨요
dict(zip(names, scores))                # {'amy': 90, 'bob': 80}       두 리스트로 딕셔너리 만들기
for name, score in zip(names, scores):  # 두 리스트를 나란히 훑기
    pass
```
> 시간 복잡도 팁: 정렬은 **O(N log N)**이에요. 반복문 안에서 매번 `sort()`를 부르면 O(N² log N)이 돼서 N이 10만이면 시간 초과예요. 정렬은 **한 번만** 하고, 가장 큰 값 하나만 필요하면 정렬 대신 `max(nums)`(**O(N)**)를 쓰세요.

### 복습: set *(Day 05)*, 영어 범위 검사 *(Day 04)*, 정렬 key *(Day 01)*
```python
sorted(set(["b", "a", "b"]))                # ['a', 'b']      중복 제거 + 정렬
all("a" <= ch <= "z" for ch in "abc")       # True            모든 글자가 영어 소문자인지
all("a" <= ch <= "z" for ch in "ab1")       # False
sorted(["bb", "a", "cc"], key=lambda w: (-len(w), w))   # ['bb', 'cc', 'a']   긴 것 먼저, 같으면 사전순
```

### 패턴 정리
| 하고 싶은 일 | 쓰는 것 |
|---|---|
| 큰 순서로 정렬 | `sorted(x, reverse=True)` |
| 숫자 내림 + 문자열 오름 | `key=lambda p: (-p[1], p[0])` |
| 문자열 기준도 내림차순 | 두 번 정렬: 보조 기준 먼저, 주 기준 나중에 |
| 딕셔너리를 값 기준으로 정렬 | `sorted(d.items(), key=lambda kv: (-kv[1], kv[0]))` |
| 값이 가장 큰 키 | `max(d, key=d.get)` |
| 번호(1부터) 붙여서 훑기 | `for i, x in enumerate(lst, 1):` |
| 두 리스트를 짝지어 훑기 | `for a, b in zip(la, lb):` |
| 모든 글자가 조건을 만족? | `all(조건 for ch in s)` |

---

## 2. 오늘의 문제 (20분)

`practice.py`를 열어 각 함수의 `pass`를 지우고 코드를 작성하세요.
다 쓰고 `practice.py`를 실행하면 문제별로 ✅ / ❌가 나와요.
실행 방법: 터미널에서 `python3 cote/day06/practice.py`

### 1. `top_k(nums, k)` — 큰 수 k개 (★)
숫자 리스트에서 **큰 수부터 k개**를 큰 순서대로 새 리스트로 돌려주세요. 같은 값이 여러 번 있으면 그만큼 세요. `k`가 리스트 길이보다 크면 전부 돌려줘요.
```
top_k([5, 1, 9, 3], 2)    → [9, 5]
top_k([4, 4, 1], 2)       → [4, 4]
top_k([1, 2], 5)          → [2, 1]
top_k([-1, -5, -3], 1)    → [-1]
```
> 힌트: `sorted(nums, reverse=True)`로 정렬한 뒤 `[:k]`로 자르세요. 슬라이싱은 범위를 넘어가도 오류가 나지 않아요.

### 2. `sort_players(players)` — 점수 내림차순, 이름은 역순 (★★)
`(이름, 점수)` 튜플의 리스트를 **점수가 높은 순**으로 정렬해 새 리스트로 돌려주세요. 점수가 같으면 **이름이 사전순으로 뒤에 오는 사람이 먼저**예요(Z → A).
```
sort_players([("bob", 90), ("amy", 90), ("cat", 80)])
    → [("bob", 90), ("amy", 90), ("cat", 80)]
sort_players([("a", 1), ("b", 2)])
    → [("b", 2), ("a", 1)]
sort_players([("kim", 70), ("lee", 70), ("park", 70)])
    → [("park", 70), ("lee", 70), ("kim", 70)]
sort_players([])             → []
```
> 힌트: 이름에는 `-`를 못 붙여요. 먼저 이름 기준 `reverse=True`로 정렬하고, 그 결과를 점수 기준(`-p[1]`)으로 한 번 더 정렬하세요. 원래 리스트는 바꾸지 마세요.

### 3. `competition_rank(scores)` — 등수 매기기 (★★)
점수 리스트가 주어지면, **입력과 같은 순서로** 각 점수의 등수를 리스트로 돌려주세요. 점수가 높을수록 1등에 가깝고, **동점은 같은 등수**이며 그다음 등수는 인원수만큼 **건너뛰어요**(1등이 두 명이면 다음은 3등).
```
competition_rank([90, 80, 90, 70])       → [1, 3, 1, 4]
competition_rank([70, 90, 80, 90, 60])   → [4, 1, 3, 1, 5]
competition_rank([5, 5, 5])              → [1, 1, 1]
competition_rank([1, 2, 3])              → [3, 2, 1]
competition_rank([])                     → []
```
> 힌트: 점수를 내림차순으로 정렬한 뒤 `enumerate(..., 1)`로 훑으면서, **처음 나온** 점수일 때만 `{점수: 등수}` 딕셔너리에 넣으세요. 마지막에 원래 `scores`를 훑으며 딕셔너리에서 꺼내요.

### 4. `word_list(text)` — 영어 소문자 단어만 골라 정렬 (★★★) *(Day 01·04·05 복습)*
공백으로 구분된 문장 `text`에서 **영어 소문자(`a`~`z`)로만 이루어진 단어**만 골라 **중복을 없애고**, **긴 단어 먼저, 길이가 같으면 사전순**으로 정렬한 리스트를 돌려주세요. 대문자·숫자·한글이 하나라도 섞인 단어는 버려요.
```
word_list("the cat the Dog 고양이 a cat is")   → ["cat", "the", "is", "a"]
word_list("apple bob apple cat")               → ["apple", "bob", "cat"]
word_list("a1 b2 ab")                          → ["ab"]
word_list("Hello World")                       → []
word_list("")                                  → []
```
> 힌트: `text.split()`으로 단어를 나누고, `all("a" <= ch <= "z" for ch in w)`로 걸러서 `set`에 담으세요. 마지막에 `sorted(..., key=lambda w: (-len(w), w))`로 정렬해요. `isalpha()`는 한글도 True라서 쓰지 마세요.

---

## 3. 다 풀었다면
`solution.py`에서 모범 답안과 비교해 보세요. 다른 방법으로 풀었어도 결과가 같으면 정답이에요.
그다음 백준 **1302 베스트셀러**(딕셔너리로 개수를 세고 `(-개수, 이름)`으로 정렬: 2번·4번 문제의 응용), **2108 통계학**(정렬과 `Counter`로 최빈값 찾기)을 풀어 보세요. 이미 푼 문제라면 건너뛰어도 돼요.
