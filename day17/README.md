# Day 17 — 파일 입출력

> 예상 시간 **약 30분** (개념 10분 + 문제 20분)
> 난이도: ★★☆☆☆

## 오늘의 목표
- `open()` 과 `with` 문으로 파일을 안전하게 열고 닫을 수 있다.
- 읽기(`"r"`), 쓰기(`"w"`), 이어쓰기(`"a"`) 모드의 차이를 안다.
- 파일을 한 번에, 또는 한 줄씩 읽어서 처리할 수 있다.
- 없는 파일을 열 때 생기는 `FileNotFoundError` 를 Day 16에서 배운 `try` / `except` 로 처리한다.

---

## 1. 개념 정리 (10분)

### 파일 열기: with open
```python
with open("memo.txt", "r", encoding="utf-8") as f:
    text = f.read()
```
- `with` 블록이 끝나면 파일이 **자동으로 닫혀요.** (`f.close()` 를 직접 부르지 않아도 돼요.)
- `encoding="utf-8"` 을 써 두면 한글이 어떤 컴퓨터에서도 깨지지 않아요.

### 모드 3가지
| 모드 | 뜻 | 파일이 없으면 | 이미 내용이 있으면 |
|---|---|---|---|
| `"r"` | 읽기 (기본값) | 오류(`FileNotFoundError`) | 그대로 읽음 |
| `"w"` | 쓰기 | 새로 만듦 | **전부 지우고** 새로 씀 |
| `"a"` | 이어쓰기 | 새로 만듦 | 맨 끝에 덧붙임 |

### 읽는 방법 3가지
파일 내용이 `"사과\n바나나\n체리\n"` 라고 할 때:
```python
with open("fruit.txt", encoding="utf-8") as f:
    text = f.read()        # "사과\n바나나\n체리\n"  (통째로 문자열 하나)

with open("fruit.txt", encoding="utf-8") as f:
    lines = f.readlines()  # ["사과\n", "바나나\n", "체리\n"]  (줄마다 리스트 원소)

with open("fruit.txt", encoding="utf-8") as f:
    for line in f:         # 한 줄씩 꺼내기 (큰 파일에도 좋아요)
        print(line.strip())
```
- 읽은 줄 끝에는 줄바꿈 `"\n"` 이 붙어 있어요. `line.strip()` 으로 없애요.

### 쓰는 방법
```python
with open("out.txt", "w", encoding="utf-8") as f:
    f.write("첫째 줄\n")     # 줄바꿈은 직접 "\n" 을 붙여야 해요
    f.write("둘째 줄\n")
```
- `print()` 와 달리 `write()` 는 줄바꿈을 **자동으로 넣지 않아요.**
- `write()` 에는 **문자열만** 넣을 수 있어요. 숫자는 `str(n)` 으로 바꿔요.

### 없는 파일 처리
```python
try:
    with open("없는파일.txt", encoding="utf-8") as f:
        text = f.read()
except FileNotFoundError:
    text = ""
```

### 패턴 정리
| 하고 싶은 일 | 쓰는 것 |
|---|---|
| 파일 전체를 문자열로 | `f.read()` |
| 줄 리스트로 | `f.readlines()` |
| 한 줄씩 처리 | `for line in f:` |
| 새로 쓰기 / 이어쓰기 | `"w"` / `"a"` 모드 + `f.write(...)` |
| 파일이 없을 때 대비 | `except FileNotFoundError` |

---

## 2. 오늘의 문제 (20분)

`practice.py`를 열어 각 함수의 `pass`를 지우고 코드를 작성하세요.
다 쓰고 `practice.py`를 실행하면 문제별로 ✅ / ❌가 나와요.
채점할 때는 임시 폴더에 문제용 파일을 알아서 만들어 주니, 직접 파일을 만들 필요는 없어요.
**값을 `print`하지 말고 `return`으로 돌려주세요.**

### 1. `count_lines(path)` — 줄 수 세기 (★)
`path` 파일의 줄 수를 돌려주세요. 빈 줄도 한 줄로 세요. 내용이 없는 파일은 `0` 이에요.
```
# sample.txt 의 내용: "사과\n바나나\n\n체리\n"
count_lines("sample.txt")   → 4
count_lines("empty.txt")    → 0     (내용 없음)
count_lines("one.txt")      → 1     (내용: "하나", 줄바꿈 없이 끝남)
```
> 힌트: `with open(path, encoding="utf-8") as f:` 안에서 `len(f.readlines())`.

### 2. `append_lines(path, lines)` — 이어서 쓰고 줄 수 확인하기 (★★)
`lines` 리스트의 문자열을 **한 줄에 하나씩** `path` 파일 **끝에 덧붙여** 쓰세요. 파일이 없으면 새로 만들어요. 쓰고 난 뒤 **파일 전체의 줄 수**를 돌려주세요.
```
# log.txt 의 내용: "시작\n"
append_lines("log.txt", ["a", "b"])   → 3     (시작, a, b)
# new.txt 는 아직 없는 파일
append_lines("new.txt", ["x"])        → 1
append_lines("log2.txt", [])          → 1     (log2.txt 의 내용: "원래\n", 덧붙일 것이 없음)
```
> 힌트: `"a"` 모드로 열고 `f.write(line + "\n")`. 쓰기가 끝나 파일이 닫힌 **뒤에** 다시 열어서 줄 수를 세세요.

### 3. `word_frequency(path)` — 단어 빈도 세기 (★★)
`path` 파일을 읽어 각 단어가 몇 번 나오는지 **딕셔너리**로 돌려주세요. 단어는 공백(띄어쓰기, 줄바꿈)으로 구분하고, 대소문자는 구분하지 않아요 (모두 소문자로).
```
# words.txt 의 내용: "Apple banana apple\nBanana cherry\napple\n"
word_frequency("words.txt")   → {"apple": 3, "banana": 2, "cherry": 1}
word_frequency("empty.txt")   → {}
# spaces.txt 의 내용: "  a   a\n\n b"
word_frequency("spaces.txt")  → {"a": 2, "b": 1}
```
> 힌트: `f.read().lower().split()` 은 공백이 몇 개든 알아서 나눠 줘요. 개수는 `counts[w] = counts.get(w, 0) + 1`.

### 4. `sum_numbers_file(path)` — 숫자 파일 합계 (★★★) *(Day 16 복습)*
한 줄에 숫자 하나씩 적힌 파일을 읽어 정수의 합을 돌려주세요.
- 앞뒤 공백은 무시하고, 빈 줄이나 정수로 바꿀 수 없는 줄(`"abc"`, `"4.5"` 등)은 **건너뛰어요.**
- 파일이 없으면(`FileNotFoundError`) `None` 을 돌려줘요.
```
# nums1.txt 의 내용: "10\nabc\n\n5\n-3\n"
sum_numbers_file("nums1.txt")     → 12
# nums2.txt 의 내용: "1\n2\n3"
sum_numbers_file("nums2.txt")     → 6
# nums3.txt 의 내용: " 4 \n4.5\n"
sum_numbers_file("nums3.txt")     → 4
sum_numbers_file("empty.txt")     → 0
sum_numbers_file("없는파일.txt")   → None
```
> 힌트: 바깥에 `try: with open(...) ... except FileNotFoundError: return None`, 줄마다 안쪽에 `try: total += int(line)` / `except ValueError: pass`. `int(" 4 ")` 는 공백이 있어도 4 가 되고, 빈 문자열 `int("")` 은 `ValueError` 예요.

---

## 3. 다 풀었다면
`solution.py`에서 모범 답안과 비교해 보세요. 다른 방법으로 풀었어도 결과가 같으면 정답이에요.
다음 시간(Day 18)에는 모듈과 import를 배웁니다.
