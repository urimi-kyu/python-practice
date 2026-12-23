# Day 02 — 슬라이싱, 문자열 메서드, 안정 정렬

> 예상 시간 **약 30분** (개념 10분 + 문제 20분)
> 난이도: ★★☆☆☆
> 이번 주 알고리즘 유형: **입출력·정렬·문자열** (백준 10825 국영수, 11656 접미사 배열을 풀기 전 준비운동)

## 오늘의 목표
- 슬라이싱 `s[a:b]`, `s[::-1]`을 **경계 실수 없이** 쓴다.
- `find`, `count`, `strip`, `startswith`, `replace` 같은 문자열 메서드가 **무엇을 돌려주는지** 정확히 안다.
- 파이썬 정렬이 **안정 정렬**이라는 성질을 써서 `reverse=True`와 "입력 순서 유지"를 다룬다.

---

## 1. 개념 정리 (10분)

### 슬라이싱 `s[시작:끝:간격]`
**끝은 포함하지 않아요.** 생략하면 처음/끝까지예요. 음수는 뒤에서부터 세요.
```python
s = "hello world"
s[1:4]      # 'ell'          1, 2, 3번 칸
s[:3]       # 'hel'          처음부터 3글자
s[-3:]      # 'rld'          마지막 3글자
s[2:]       # 'llo world'    2번 칸부터 끝까지
s[:-1]      # 'hello worl'   마지막 한 글자 빼고
s[::2]      # 'hlowrd'       두 칸씩
s[::-1]     # 'dlrow olleh'  뒤집기
```
- 범위를 벗어나도 **에러가 나지 않아요.** `"abc"[5:9]`는 `''`예요. (인덱스 `"abc"[5]`는 에러!)
- 리스트도 똑같이 슬라이싱해요. `lst[:2]`는 앞 두 개예요.

### 자주 쓰는 문자열 메서드
```python
"banana".find("an")        # 1     처음 나온 위치. 없으면 -1 (에러 아님)
"banana".find("an", 2)     # 3     2번 칸부터 다시 찾기
"banana".index("n")        # 2     find와 같지만 없으면 에러
"aaaa".count("aa")         # 2     겹치지 않게 센 개수 (겹치는 건 안 셈!)
"  a b \n".strip()         # 'a b' 양쪽 공백·줄바꿈 제거 (rstrip은 오른쪽만)
"xxhixx".strip("x")        # 'hi'  지정한 글자 제거
"a,b,,c".split(",")        # ['a', 'b', '', 'c']   구분자를 주면 빈 칸도 남아요
"a  b".split()             # ['a', 'b']            구분자 없으면 공백 덩어리 처리
"abc".startswith("ab")     # True     endswith도 같아요
"a-b-c".replace("-", "")   # 'abc'    모두 바꿔서 새 문자열을 돌려줘요
"7".zfill(3)               # '007'    앞을 0으로 채우기
```
- 문자열은 **바뀌지 않아요(불변).** `s.replace(...)`는 새 문자열을 돌려주니 `s = s.replace(...)`처럼 받아야 해요.
- `"".join(map(str, [1, 2, 3]))`처럼 숫자 리스트를 이어 붙일 때는 `map(str, ...)`이 필요해요.

### 안정 정렬과 `reverse=True`
정렬 기준 값이 같은 것들은 **원래 순서를 그대로** 지켜요. `reverse=True`를 써도 같은 값끼리는 원래 순서가 유지돼요.
```python
st = [("kim", 90), ("lee", 85), ("park", 90), ("choi", 85)]
sorted(st, key=lambda x: x[1], reverse=True)
# [('kim', 90), ('park', 90), ('lee', 85), ('choi', 85)]   점수만 봤는데 동점은 입력 순서 그대로

sorted(st, key=lambda x: (-x[1], x[0]))
# [('kim', 90), ('park', 90), ('choi', 85), ('lee', 85)]   동점은 이름순
```
- 기준이 문자열이라 `-`를 못 붙일 땐 **두 번 정렬**해도 돼요. 덜 중요한 기준으로 먼저, 중요한 기준으로 나중에 정렬해요.
```python
a = sorted(st, key=lambda x: x[0])           # 1) 이름순
a.sort(key=lambda x: x[1], reverse=True)     # 2) 점수 큰 순 (동점은 1)의 이름순이 그대로)
```
> 시간 복잡도 팁: 슬라이싱은 잘라 낸 길이만큼 **복사**해요(O(길이)). 반복문 안에서 `s[i:]`를 계속 만들면 전체가 O(N²)이 될 수 있으니, N이 10만이면 인덱스로 비교하는 쪽을 생각하세요.

### 복습: 한 줄 입력과 `Counter` *(Day 01)*
```python
import sys
input = sys.stdin.readline
line = input().rstrip()                       # 줄바꿈 제거
cnt = Counter(ch for ch in line.lower() if "a" <= ch <= "z")
sorted(cnt, key=lambda c: (-cnt[c], c))      # 많이 나온 순, 같으면 사전순
```

### 패턴 정리
| 하고 싶은 일 | 쓰는 것 |
|---|---|
| 뒤집기 / 앞 k개 / 뒤 k개 | `s[::-1]` / `s[:k]` / `s[-k:]` |
| 위치 찾기 (없으면 -1) | `s.find(t)`, `s.find(t, 시작)` |
| 양쪽 공백 제거 | `s.strip()` |
| 접두사·접미사 검사 | `startswith`, `endswith` |
| 큰 순 + 동점은 입력 순서 | `sorted(x, key=..., reverse=True)` |
| 숫자 큰 순 + 문자열 사전순 | `key=lambda x: (-x[0], x[1])` |

---

## 2. 오늘의 문제 (20분)

`practice.py`를 열어 각 함수의 `pass`를 지우고 코드를 작성하세요.
다 쓰고 `practice.py`를 실행하면 문제별로 ✅ / ❌가 나와요.
실행 방법: 터미널에서 `python3 cote/day02/practice.py`

### 1. `is_palindrome(s)` — 회문인지 확인하기 (★)
문자열 `s`의 **양쪽 공백을 지우고 소문자로 바꾼 뒤**, 앞에서 읽으나 뒤에서 읽으나 같으면 `True`, 아니면 `False`를 돌려주세요. 빈 문자열은 `True`예요. 가운데 공백은 그대로 비교해요.
```
is_palindrome("Level")         → True
is_palindrome("  abba \n")     → True
is_palindrome("ab")            → False
is_palindrome("a b a")         → True
is_palindrome("")              → True
```
> 힌트: 정리한 문자열을 `t`라고 하면 `t == t[::-1]`이에요.

### 2. `count_overlap(s, sub)` — 겹치는 것까지 세기 (★★)
`s` 안에 `sub`가 **겹치는 경우까지 포함해** 몇 번 나오는지 돌려주세요. (`sub`는 비어 있지 않아요.)
```
count_overlap("aaaa", "aa")        → 3      # str.count는 2를 돌려줘요
count_overlap("abababa", "aba")    → 3
count_overlap("hello", "l")        → 2
count_overlap("abc", "d")          → 0
```
> 힌트: `s.find(sub, 시작)`으로 찾고, 찾았으면 **다음 시작을 `찾은 위치 + 1`**로 옮겨 계속 찾으세요. `-1`이면 멈춰요.

### 3. `rank_students(students)` — 점수순, 동점은 입력 순서 (★★)
`(이름, 점수)` 튜플의 리스트 `students`를 **점수가 높은 순서**로 정렬해 돌려주세요. 점수가 같으면 **입력에 나온 순서 그대로** 둬요. (이름순이 아니에요!)
```
rank_students([("kim", 90), ("lee", 85), ("park", 90)])
  → [("kim", 90), ("park", 90), ("lee", 85)]
rank_students([("b", 1), ("a", 1)])    → [("b", 1), ("a", 1)]
rank_students([])                      → []
```
> 힌트: 정렬은 안정 정렬이에요. 점수만 key로 두고 `reverse=True`를 쓰면 동점 순서가 그대로 남아요. 점수에 `-`를 붙이는 방법도 같은 결과예요.

### 4. `top_two_letters(s)` — 가장 많이 나온 알파벳 두 개 (★★★) *(Day 01 복습)*
문자열 `s`에서 **영어 알파벳만** 대소문자 구분 없이 세어서, **많이 나온 순서**(같으면 알파벳순)로 **최대 두 글자**를 소문자로 이어 붙인 문자열을 돌려주세요. 알파벳이 하나뿐이면 한 글자, 하나도 없으면 `""`이에요.
```
top_two_letters("Mississippi")     → "is"     # i 4번, s 4번 → 사전순 i, s (p는 2번)
top_two_letters("aAbBb c!")        → "ba"    # b 3번, a 2번
top_two_letters("zz")              → "z"
top_two_letters("123 !?")          → ""
```
> 힌트: `Counter`로 센 뒤 `sorted(cnt, key=lambda c: (-cnt[c], c))`로 줄 세우고, 슬라이싱 `[:2]`로 두 개만 자르고, `"".join()`으로 합치세요. 알파벳 검사는 `"a" <= ch <= "z"`로 하세요.

---

## 3. 다 풀었다면
`solution.py`에서 모범 답안과 비교해 보세요. 다른 방법으로 풀었어도 결과가 같으면 정답이에요.
그다음 백준 **10825 국영수**(튜플 key에 `-`와 문자열을 같이 쓰는 연습), **11656 접미사 배열**(슬라이싱 `s[i:]` 연습)을 풀어 보세요. 이미 푼 문제라면 건너뛰어도 돼요.
