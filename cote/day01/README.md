# Day 01 — 빠른 입력, 정렬 key, 문자열 다루기

> 예상 시간 **약 30분** (개념 10분 + 문제 20분)
> 난이도: ★★☆☆☆
> 이번 주 알고리즘 유형: **입출력·정렬·문자열** (백준 1181 단어 정렬, 10814 나이순 정렬을 풀기 전 준비운동)

## 오늘의 목표
- 백준식 입력을 `sys.stdin.readline`으로 **빠르게, 실수 없이** 받는다.
- `sorted(key=...)`에 **튜플**과 **음수**를 써서 "A는 오름차순, B는 내림차순" 같은 여러 기준 정렬을 한다.
- `ord`/`chr`, `split`/`join` 같은 코테 단골 문자열 도구를 손에 익힌다.

---

## 1. 개념 정리 (10분)

### 빠른 입력: `sys.stdin.readline`
입력 줄이 많으면 `input()`이 느려서 시간 초과가 나요. 코테에서는 맨 위에 이렇게 써 두세요.
```python
import sys
input = sys.stdin.readline        # 이제 input()이 빨라져요

n = int(input())                  # int()는 끝의 줄바꿈을 알아서 무시해요
nums = list(map(int, input().split()))   # "5 3 10\n" → [5, 3, 10]
word = input().rstrip()           # 문자열은 끝의 "\n"을 꼭 지우세요!
```
- `split()`을 괄호 안에 아무것도 없이 쓰면 **공백 여러 개, 앞뒤 공백, 줄바꿈**을 모두 알아서 처리해요.
- `readline()`으로 받은 문자열에는 끝에 `"\n"`이 붙어 있어요. `rstrip()` 없이 `len(word)`를 재면 1이 더 나와요.

### 정렬 key: 튜플로 기준 여러 개
```python
words = ["bb", "a", "ccc", "ab"]
sorted(words, key=len)                       # ['a', 'bb', 'ab', 'ccc']  길이만
sorted(words, key=lambda w: (len(w), w))     # ['a', 'ab', 'bb', 'ccc']  길이 → 같으면 사전순
```
- 튜플은 **앞 값부터 비교**하고, 같을 때만 뒤 값을 봐요.
- **숫자 기준을 내림차순**으로 하고 싶으면 앞에 `-`를 붙여요.
```python
people = [("kim", 20), ("lee", 25), ("park", 20)]
sorted(people, key=lambda p: (-p[1], p[0]))  # 나이 큰 순 → 같으면 이름순
# [('lee', 25), ('kim', 20), ('park', 20)]
```
- 파이썬 정렬은 **안정 정렬**이에요. key가 같으면 **원래 순서를 그대로** 지켜요. (백준 10814 나이순 정렬이 이 성질을 써요!)
- 정렬은 **O(N log N)**이에요. N이 10만이어도 충분히 빨라요.

### 문자열 도구
```python
ord("a"), ord("z"), ord("A")      # 97 122 65     글자 → 번호
chr(98)                           # 'b'           번호 → 글자
(ord("y") - ord("a") + 3) % 26    # 1             'y'에서 3칸 가면 → 'b' 자리
"c".isalpha(), "C".isupper()      # True True
"a b c".split()                   # ['a', 'b', 'c']
"-".join(["a", "b", "c"])         # 'a-b-c'
"hello"[::-1]                     # 'olleh'
```
> 시간 복잡도 팁: 반복문 안에서 `s += ch`로 문자열을 계속 이어 붙이기보다, 리스트에 `append` 한 뒤 마지막에 `"".join(리스트)` 하는 습관을 들이세요. 긴 입력에서 더 안전해요.

### 개수 세기: `Counter` *(Day 08 딕셔너리 복습)*
```python
from collections import Counter
cnt = Counter("banana")           # Counter({'a': 3, 'n': 2, 'b': 1})
cnt["a"], cnt["z"]                # 3 0     없는 글자도 에러 없이 0
min(cnt, key=lambda c: (-cnt[c], c))   # 'a'   가장 많은 글자(같으면 사전순 앞)
```

### 패턴 정리
| 하고 싶은 일 | 쓰는 것 |
|---|---|
| 빠르게 한 줄 받기 | `input = sys.stdin.readline` |
| 숫자 여러 개 받기 | `list(map(int, input().split()))` |
| 문자열 한 줄 받기 | `input().rstrip()` |
| 여러 기준 정렬 | `key=lambda x: (기준1, 기준2)` |
| 숫자 내림차순 기준 | `key=lambda x: -x` |
| 글자 ↔ 번호 | `ord()`, `chr()` |
| 개수 세기 | `Counter` |

---

## 2. 오늘의 문제 (20분)

`practice.py`를 열어 각 함수의 `pass`를 지우고 코드를 작성하세요.
다 쓰고 `practice.py`를 실행하면 문제별로 ✅ / ❌가 나와요.
실행 방법: PyCharm에서 `cote/day01/practice.py`를 열고 ▶ 버튼, 또는 터미널에서 `python3 cote/day01/practice.py`

### 1. `read_ints(line)` — 한 줄에서 숫자 읽기 (★)
`sys.stdin.readline()`으로 받은 것 같은 문자열 한 줄 `line`이 들어와요. 공백으로 구분된 정수들을 **리스트로** 돌려주세요. 끝에 `"\n"`이 있을 수도, 공백이 여러 개일 수도 있어요. 숫자가 없으면 빈 리스트예요.
```
read_ints("5 3 10\n")       → [5, 3, 10]
read_ints("  -1   2 \n")    → [-1, 2]
read_ints("\n")             → []
```
> 힌트: `split()`은 괄호를 비워 두면 공백 여러 개와 `"\n"`을 모두 알아서 처리해요.

### 2. `sort_points(points)` — 점 정렬하기 (★★)
`(x, y)` 튜플의 리스트 `points`를 **y가 작은 순서**로, y가 같으면 **x가 큰 순서**로 정렬해 돌려주세요.
```
sort_points([(1, 2), (3, 1), (2, 2)])    → [(3, 1), (2, 2), (1, 2)]
sort_points([(0, 0), (5, 0), (-5, 0)])   → [(5, 0), (0, 0), (-5, 0)]
sort_points([])                          → []
```
> 힌트: 기준이 두 개이고 방향이 서로 달라요. 튜플 key에서 내림차순인 쪽에만 `-`를 붙여 보세요.

### 3. `shift_letters(s, k)` — 알파벳 k칸 밀기 (★★)
문자열 `s`의 **알파벳만** `k`칸 뒤 글자로 바꿔 돌려주세요. `z` 다음은 다시 `a`예요. 대문자는 대문자로, 소문자는 소문자로 남고, 숫자·공백·기호는 그대로 둬요. `k`는 26보다 크거나 음수일 수도 있어요.
```
shift_letters("abc", 1)          → "bcd"
shift_letters("xyz", 3)          → "abc"
shift_letters("Hello, World!", 13) → "Uryyb, Jbeyq!"
shift_letters("b", -2)           → "z"
```
> 힌트: 소문자라면 `chr((ord(ch) - ord("a") + k) % 26 + ord("a"))`. 대문자는 `"A"`를 기준으로 똑같이 해요. 파이썬의 `%`는 음수에도 0~25를 돌려줘요. 결과는 리스트에 모아 `"".join()`으로 합치세요.

### 4. `most_frequent_letter(s)` — 가장 많이 나온 알파벳 (★★★) *(Day 08 딕셔너리 복습)*
문자열 `s`에서 **알파벳만** 대소문자 구분 없이 세어서, 가장 많이 나온 글자를 **소문자로** 돌려주세요. 개수가 같으면 **알파벳순으로 앞선 글자**를 고르고, 알파벳이 하나도 없으면 빈 문자열 `""`을 돌려줘요.
```
most_frequent_letter("Mississippi")   → "i"      # i 4번, s 4번 → 사전순으로 i
most_frequent_letter("aAbB c!")       → "a"      # a 2번, b 2번 → a
most_frequent_letter("123 !?")        → ""
```
> 힌트: `s.lower()`로 바꾼 뒤 `isalpha()`인 글자만 `Counter`에 넣고, `min(cnt, key=lambda c: (-cnt[c], c))`처럼 "개수는 큰 순, 글자는 작은 순"을 한 번에 고르세요. `Counter`가 비었는지 먼저 확인해야 `min`에서 에러가 안 나요.

---

## 3. 다 풀었다면
`solution.py`에서 모범 답안과 비교해 보세요. 다른 방법으로 풀었어도 결과가 같으면 정답이에요.
그다음 백준 **1181 단어 정렬**, **10814 나이순 정렬**을 풀어 보세요. 오늘 배운 `readline`, 튜플 key, 안정 정렬이 그대로 쓰여요.
