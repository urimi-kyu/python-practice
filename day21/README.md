# Day 21 — 3주차 종합 복습

> 예상 시간 **약 30분** (개념 10분 + 문제 20분)
> 난이도: ★★★☆☆

## 오늘의 목표
- 3주차에 배운 재귀, 예외 처리, 파일 입출력, 람다/정렬, `enumerate` 를 한 번에 다시 써 본다.
- 여러 도구를 **조합**해서 하나의 문제를 푸는 연습을 한다.

---

## 1. 개념 정리 (10분) — 3주차 한눈에 보기

### 재귀 (Day 15)
```python
def power(base, exp):
    if exp == 0:                       # 멈추는 조건(기저 조건)
        return 1
    return base * power(base, exp - 1) # 더 작은 문제로 줄이기
```
- 항상 **멈추는 조건**을 먼저 쓰고, 호출할 때마다 문제가 **작아지게** 만드세요.

### 예외 처리 (Day 16)
```python
try:
    n = int("abc")
except ValueError:
    n = 0
```
- 오류가 날 수 있는 줄만 `try` 로 감싸고, 예상되는 오류 종류를 `except` 에 적어요.

### 파일 입출력 (Day 17)
```python
with open("data.txt", "r", encoding="utf-8") as f:
    for line in f:
        print(line.strip())
```
- 없는 파일을 열면 `FileNotFoundError` 가 나요. `try/except` 와 함께 쓰면 안전해요.

### 모듈 (Day 18) · 람다/정렬 (Day 19) · enumerate (Day 20)
```python
words = ["banana", "fig", "apple"]
print(sorted(words, key=lambda w: (len(w), w)))   # ['fig', 'apple', 'banana']

for i, w in enumerate(words, start=1):
    print(f"{i}등 {w}")
```
- `sorted(..., key=lambda ...)` 의 key 에 튜플을 주면 **첫 번째 기준 → 두 번째 기준** 순으로 비교해요.
- 내림차순은 `reverse=True`, 또는 숫자 앞에 `-` 를 붙여요: `key=lambda p: -p[1]`
- `sorted` 는 **안정 정렬**이에요. 기준값이 같으면 원래 순서가 유지돼요.

### 패턴 정리
| 하고 싶은 일 | 쓰는 것 |
|---|---|
| 문제를 작게 줄여 풀기 | 재귀 (기저 조건 + 호출) |
| 잘못된 값 건너뛰기 | `try: ... except ValueError: continue` |
| 파일 한 줄씩 읽기 | `with open(...) as f: for line in f:` |
| 기준 바꿔 정렬 | `sorted(x, key=lambda ...)` |
| 순위 번호 붙이기 | `enumerate(x, start=1)` |

---

## 2. 오늘의 문제 (20분)

`practice.py`를 열어 각 함수의 `pass`를 지우고 코드를 작성하세요.
다 쓰고 `practice.py`를 실행하면 문제별로 ✅ / ❌가 나와요.
**값을 `print`하지 말고 `return`으로 돌려주세요.**

### 1. `power(base, exp)` — 거듭제곱 (★)
`base` 의 `exp` 제곱을 **재귀**로 계산해 돌려주세요. `exp` 는 0 이상의 정수예요. (`**` 연산자는 쓰지 마세요!)
```
power(2, 10)   → 1024
power(5, 0)    → 1
power(3, 1)    → 3
power(7, 2)    → 49
```
> 힌트: `exp == 0` 이면 `1`. 아니면 `base * power(base, exp - 1)`

### 2. `parse_scores(text)` — 점수만 골라내기 (★★)
공백으로 구분된 문자열 `text` 에서 **정수로 바꿀 수 있는 조각만** 골라 정수 리스트로 돌려주세요. 순서는 그대로예요.
```
parse_scores("80 abc 95")     → [80, 95]
parse_scores("1 2.5 3")       → [1, 3]      ("2.5" 는 int 로 바꾸면 오류)
parse_scores("  7   8 ")      → [7, 8]
parse_scores("")              → []
```
> 힌트: `text.split()` 로 나눈 뒤, 조각마다 `try: int(...) except ValueError:`

### 3. `top_words(path, n)` — 많이 나온 단어 (★★)
파일 `path` 안의 단어(공백으로 구분, **소문자로 통일**)를 세어서, 많이 나온 순으로 `n` 개를 `(단어, 횟수)` 튜플 리스트로 돌려주세요. **횟수가 같으면 단어의 가나다(알파벳) 순**이에요. 파일이 없거나 비어 있으면 빈 리스트예요.
```
(words.txt 내용: "b a b" / "c a b")
top_words("words.txt", 2)    → [("b", 3), ("a", 2)]

(ties.txt 내용: "x y z y x")
top_words("ties.txt", 3)     → [("x", 2), ("y", 2), ("z", 1)]

(case.txt 내용: "Apple apple")
top_words("case.txt", 5)     → [("apple", 2)]

top_words("없는파일.txt", 3)  → []
```
> 힌트: 딕셔너리로 세고 → `sorted(counts.items(), key=lambda p: (-p[1], p[0]))[:n]`

### 4. `rank_students(path)` — 성적 순위표 (★★★) *(Day 17·20 종합)*
파일의 각 줄은 `이름,점수` 형식이에요. 점수가 높은 순으로 줄 세워 `"1등 이름 점수점"` 형태의 문자열 리스트를 돌려주세요.
- 형식이 틀린 줄(쉼표가 없거나, 점수가 정수가 아닌 줄)과 빈 줄은 **건너뛰어요**.
- 점수가 같으면 **파일에 먼저 나온 사람**이 앞이에요. (동점이어도 등수 번호는 겹치지 않게 1, 2, 3… 순서대로)
- 파일이 없으면 빈 리스트예요.
```
(scores.txt 내용)
철수,80
영희,95
민수,abc

지수,95
솔
하나,70

rank_students("scores.txt")
→ ["1등 영희 95점", "2등 지수 95점", "3등 철수 80점", "4등 하나 70점"]

rank_students("없는파일.txt")   → []
```
> 힌트: 줄마다 `line.strip().split(",")` → 조각이 2개이고 `int(점수)` 가 되는 줄만 `(이름, 점수)` 로 모으기 → `sorted(key=lambda p: -p[1])` (안정 정렬이라 동점은 원래 순서) → `enumerate(..., start=1)`

---

## 3. 다 풀었다면
`solution.py`에서 모범 답안과 비교해 보세요. 다른 방법으로 풀었어도 결과가 같으면 정답이에요.
다음 시간(Day 22)부터는 4주차, **클래스와 객체지향**을 시작합니다.
