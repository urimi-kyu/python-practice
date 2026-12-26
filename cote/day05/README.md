# Day 05 — set으로 중복 제거·빠른 탐색, 이진수·진법 변환

> 예상 시간 **약 30분** (개념 10분 + 문제 20분)
> 난이도: ★★☆☆☆
> 이번 주 알고리즘 유형: **입출력·정렬·문자열** (백준 10815 숫자 카드, 11576 Base Conversion을 풀기 전 준비운동)

## 오늘의 목표
- `set`으로 **중복을 없애고**, `in`으로 **빠르게 찾는** 코드를 쓴다.
- 처음 나온 순서를 지키면서 중복을 빼는 `seen` 패턴을 익힌다.
- `bin`, `int(문자열, 진법)`, `divmod`로 **숫자와 진법**을 자유롭게 오간다.

---

## 1. 개념 정리 (10분)

### set — 중복 없는 모음
```python
nums = [3, 1, 3, 2, 1]
s = set(nums)               # {1, 2, 3}     중복이 사라져요
sorted(s)                   # [1, 2, 3]     set은 순서가 없어서 정렬하려면 sorted
sorted(set(nums))           # [1, 2, 3]     "중복 제거 + 오름차순"은 이 한 줄
3 in s                      # True
len(s)                      # 3             서로 다른 값의 개수
```
- `{}`는 빈 **딕셔너리**예요. 빈 set은 `set()`으로 만들어요.
- 원소 추가는 `s.add(x)`, 없애기는 `s.discard(x)`(없어도 오류 없음)예요.

### 집합 연산
```python
a = {1, 2, 3}
b = {2, 3, 4}
a & b       # {2, 3}          교집합 (둘 다에 있는 것)
a | b       # {1, 2, 3, 4}    합집합
a - b       # {1}             차집합 (a에만 있는 것)
a ^ b       # {1, 4}          한쪽에만 있는 것
```

### 처음 나온 순서를 지키며 중복 빼기
`set`은 순서를 보장하지 않으니, 순서가 중요하면 **`seen` 집합을 따로 두고** 리스트에 모아요.
```python
seen = set()
result = []
for x in [3, 1, 3, 2, 1]:
    if x not in seen:       # 처음 보는 값만
        seen.add(x)
        result.append(x)
# result == [3, 1, 2]
```
> 시간 복잡도 팁: `x in 리스트`는 처음부터 훑어서 **O(N)**, `x in set`(`dict`도 같아요)은 **평균 O(1)**이에요. N이 10만이라면 `for x in b: if x in a_list`는 최악 100억 번(O(N·M))이라 시간 초과가 나요. 먼저 `a_set = set(a_list)`로 바꿔 두면 O(N + M)으로 끝나요.

### 숫자 ↔ 진법 문자열
```python
bin(10)              # '0b1010'    2진수 문자열 (앞의 '0b'가 붙어요)
bin(10)[2:]          # '1010'      앞 두 글자를 슬라이싱으로 떼기
bin(10).count("1")   # 2           2진수에서 1의 개수
format(10, "b")      # '1010'      '0b' 없이 바로 (8진수는 "o", 16진수 소문자는 "x")
int("1010", 2)       # 10          2진수 문자열 → 숫자
int("ff", 16)        # 255         16진수 문자열 → 숫자
int("Z", 36)         # 35          36진법까지 가능 (0-9, a-z)
```
- `int(s, 진법)`은 어떤 진법에서 **10진수로** 바꿔요. `s`는 문자열이어야 해요.
- 반대 방향(10진수 → 임의의 진법)은 `bin`처럼 내장 함수가 없어서 **직접 나눠요**.
```python
DIGITS = "0123456789ABCDEF"
def to_base(n, b):
    if n == 0:
        return "0"                  # 0은 반복문이 한 번도 안 돌아서 따로 처리
    result = []
    while n > 0:
        n, r = divmod(n, b)         # 몫과 나머지를 한 번에 (n = n // b, r = n % b)
        result.append(DIGITS[r])    # 나머지 r번째 글자
    return "".join(reversed(result))  # 나머지는 낮은 자리부터 나오니까 뒤집기
to_base(10, 2)    # '1010'
to_base(255, 16)  # 'FF'
```

### 복습: Counter 교집합 *(Day 01)* 과 영어 범위 검사 *(Day 04)*
```python
from collections import Counter
Counter("aabbc") & Counter("abbbd")      # Counter({'b': 2, 'a': 1})   각 글자의 작은 개수만 남겨요
c = Counter("aabbc") & Counter("abbbd")
sorted(c.elements())                     # ['a', 'b', 'b']    개수만큼 풀어서 나열
"a" <= "가" <= "z"                        # False   isalpha()와 달리 한글은 걸러져요
```

### 패턴 정리
| 하고 싶은 일 | 쓰는 것 |
|---|---|
| 중복 제거 + 오름차순 | `sorted(set(nums))` |
| 서로 다른 값의 개수 | `len(set(nums))` |
| 처음 나온 순서 유지하며 중복 제거 | `seen = set()` + `if x not in seen:` |
| 둘 다 / 한쪽에만 있는 것 | `a & b` / `a - b` |
| 많이 찾아야 할 때 | 리스트를 `set`으로 바꿔 `in` (O(1)) |
| 2진수에서 1의 개수 | `bin(n).count("1")` |
| k진법 문자열 → 숫자 | `int(s, k)` |
| 숫자 → k진법 문자열 | `divmod`로 나머지를 모은 뒤 뒤집기 |
| Counter끼리 작은 쪽 개수만 | `Counter(a) & Counter(b)` |

---

## 2. 오늘의 문제 (20분)

`practice.py`를 열어 각 함수의 `pass`를 지우고 코드를 작성하세요.
다 쓰고 `practice.py`를 실행하면 문제별로 ✅ / ❌가 나와요.
실행 방법: 터미널에서 `python3 cote/day05/practice.py`

### 1. `dedupe_keep_order(nums)` — 처음 나온 순서로 중복 빼기 (★)
숫자 리스트에서 **중복을 없애되**, 각 값이 **처음 나온 순서**는 그대로 두고 새 리스트로 돌려주세요.
```
dedupe_keep_order([3, 1, 3, 2, 1])   → [3, 1, 2]
dedupe_keep_order([5, 5, 5])         → [5]
dedupe_keep_order([])                → []
dedupe_keep_order([-1, 0, -1, 0])    → [-1, 0]
```
> 힌트: `seen = set()`과 `result = []`를 두고, 처음 보는 값만 `seen.add`와 `result.append`를 해요. `sorted(set(nums))`는 순서가 바뀌어서 안 돼요.

### 2. `sort_by_ones(nums)` — 2진수 1의 개수로 정렬 (★★)
양의 정수 리스트를 **2진수로 썼을 때 1의 개수가 적은 순**으로 정렬해 새 리스트로 돌려주세요. 1의 개수가 같으면 **값이 작은 수가 먼저**예요.
```
sort_by_ones([5, 3, 8, 1])         → [1, 8, 3, 5]
                                    # 1→'1'(1개), 8→'1000'(1개), 3→'11'(2개), 5→'101'(2개)
sort_by_ones([7, 6, 5, 4])         → [4, 5, 6, 7]
sort_by_ones([])                   → []
sort_by_ones([2, 2, 1])            → [1, 2, 2]
```
> 힌트: `sorted(nums, key=lambda x: (bin(x).count("1"), x))`처럼 튜플 key를 쓰세요. 원래 리스트(`nums`)를 바꾸지 않고 새 리스트를 돌려줘요.

### 3. `convert_base(s, a, b)` — a진법을 b진법으로 (★★)
`a`진법으로 쓴 문자열 `s`를 `b`진법 문자열로 바꿔 돌려주세요. `2 <= a, b <= 16`이고, 10~15는 **대문자** `A`~`F`로 써요. `s`는 대문자 또는 소문자로 올 수 있어요. 결과가 0이면 `"0"`이에요.
```
convert_base("1010", 2, 10)   → "10"
convert_base("ff", 16, 2)     → "11111111"
convert_base("255", 10, 16)   → "FF"
convert_base("0", 10, 2)      → "0"
convert_base("A", 16, 8)      → "12"
```
> 힌트: 먼저 `n = int(s, a)`로 숫자로 만들고(대소문자 모두 처리돼요), 그다음 `divmod(n, b)`를 반복해 나머지를 `"0123456789ABCDEF"`에서 골라 모으세요. 마지막에 뒤집는 것을 잊지 마세요. `n == 0`일 때는 반복문이 안 돌아요.

### 4. `common_letters(a, b)` — 둘 다에 나온 글자 (★★★) *(Day 01 Counter + Day 04 범위 검사 복습)*
두 문자열 `a`, `b`에서 **영어 소문자(`a`~`z`)만** 보고, 각 글자를 `a`와 `b`에서 나온 개수 중 **작은 쪽만큼** 알파벳 순으로 이어 붙인 문자열을 돌려주세요. 공통 글자가 없으면 `""`예요. 대문자, 숫자, 한글은 무시해요.
```
common_letters("aabbc", "abbbd")     → "abb"
common_letters("hello", "world")     → "lo"       # l은 hello에 2번, world에 1번 → 1번
common_letters("abc", "xyz")         → ""
common_letters("Aa가a", "aA1a")       → "aa"       # 소문자 a만: a 쪽 2개, b 쪽 2개
```
> 힌트: 소문자만 걸러서 `Counter`를 두 개 만든 뒤 `ca & cb`를 하고, `"".join(sorted(c.elements()))`로 이어요. `isalpha()`는 한글도 True라서 쓰지 마세요.

---

## 3. 다 풀었다면
`solution.py`에서 모범 답안과 비교해 보세요. 다른 방법으로 풀었어도 결과가 같으면 정답이에요.
그다음 백준 **10815 숫자 카드**(내 카드 목록을 `set`으로 만들어 `in`으로 확인), **11576 Base Conversion**(`int`와 `divmod`로 진법 바꾸기: 3번 문제의 응용)을 풀어 보세요. 이미 푼 문제라면 건너뛰어도 돼요.
