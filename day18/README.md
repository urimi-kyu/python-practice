# Day 18 — 모듈과 import

> 예상 시간 **약 30분** (개념 10분 + 문제 20분)
> 난이도: ★★☆☆☆

## 오늘의 목표
- 모듈이 무엇인지 알고 `import` 로 가져다 쓸 수 있다.
- `import 모듈`, `from 모듈 import 이름`, `import 모듈 as 별명` 세 가지 방법을 구분한다.
- 자주 쓰는 표준 모듈 `math`, `datetime`, `os.path`, `json` 을 간단히 쓸 수 있다.
- Day 17에서 배운 파일 입출력과 함께 써 본다.

---

## 1. 개념 정리 (10분)

### 모듈이란?
**모듈**은 누군가 미리 만들어 둔 함수·값 모음 파일이에요. 파이썬에는 **표준 라이브러리**라는 이름으로 유용한 모듈이 기본으로 들어 있어서, 설치 없이 `import` 만 하면 바로 쓸 수 있어요.

### import 하는 세 가지 방법
```python
import math                  # 1) 모듈 통째로: 모듈이름.이름 으로 사용
print(math.sqrt(16))         # 4.0
print(math.pi)               # 3.141592653589793

from math import sqrt, pi    # 2) 필요한 것만: 이름만 바로 사용
print(sqrt(16))              # 4.0

import datetime as dt        # 3) 별명 붙이기: 긴 이름을 줄일 때
print(dt.date(2026, 12, 25)) # 2026-12-25
```
- `import` 문은 보통 파일 **맨 위**에 모아서 써요.
- `from math import *` 는 이름이 뒤섞여서 헷갈리기 쉬우니 피해요.

### math — 수학 도구
```python
import math
math.sqrt(9)      # 3.0   제곱근
math.pi           # 3.14159...
math.ceil(2.1)    # 3     올림
math.floor(2.9)   # 2     내림
math.gcd(12, 18)  # 6     최대공약수
```

### datetime — 날짜 다루기
```python
from datetime import date

d1 = date.fromisoformat("2026-12-15")   # "YYYY-MM-DD" 문자열 → 날짜
d2 = date(2026, 12, 25)
print((d2 - d1).days)                    # 10   날짜끼리 빼면 차이(일 수)
print(d1.year, d1.month, d1.day)         # 2026 12 15
```

### os.path — 파일 이름 다루기
```python
import os
os.path.splitext("report.pdf")        # ("report", ".pdf")  이름과 확장자 분리
os.path.basename("a/b/report.pdf")    # "report.pdf"        경로에서 파일 이름만
os.path.exists("memo.txt")            # True / False        파일이 있는지
```

### json — 딕셔너리를 파일로 주고받기
```python
import json

with open("data.json", "w", encoding="utf-8") as f:
    json.dump({"이름": "철수", "점수": 80}, f, ensure_ascii=False)

with open("data.json", encoding="utf-8") as f:
    data = json.load(f)        # {"이름": "철수", "점수": 80}
```
- `ensure_ascii=False` 를 써야 한글이 `\uXXXX` 로 바뀌지 않아요.

### 내가 만든 파일도 모듈이에요
`tools.py` 안에 `def double(x): ...` 를 만들어 두면, 같은 폴더의 다른 파일에서 `from tools import double` 로 쓸 수 있어요.
또 파일을 **직접 실행**할 때만 돌리고 싶은 코드는 이렇게 감싸요.
```python
if __name__ == "__main__":
    run()
```
`practice.py` 맨 아래에도 이 줄이 있죠? 다른 파일이 `import` 할 때는 실행되지 않고, 직접 실행할 때만 채점이 돌아요.

### 패턴 정리
| 하고 싶은 일 | 쓰는 것 |
|---|---|
| 모듈 통째로 가져오기 | `import math` → `math.sqrt(...)` |
| 필요한 것만 가져오기 | `from math import sqrt` |
| 별명 붙이기 | `import datetime as dt` |
| 올림 / 내림 | `math.ceil` / `math.floor` |
| 날짜 차이 | `date.fromisoformat(...)` 끼리 빼고 `.days` |
| 확장자 분리 | `os.path.splitext(이름)` |
| JSON 파일 읽기 / 쓰기 | `json.load(f)` / `json.dump(data, f)` |

---

## 2. 오늘의 문제 (20분)

`practice.py`를 열어 각 함수의 `pass`를 지우고 코드를 작성하세요. 필요한 `import` 는 파일 위쪽에 직접 추가하세요.
다 쓰고 `practice.py`를 실행하면 문제별로 ✅ / ❌가 나와요.
채점할 때는 임시 폴더에 문제용 파일을 알아서 만들어 주니, 직접 파일을 만들 필요는 없어요.
**값을 `print`하지 말고 `return`으로 돌려주세요.**

### 1. `circle_area(r)` — 원의 넓이 (★)
반지름 `r` 인 원의 넓이를 **소수 둘째 자리까지 반올림**해서 돌려주세요. (`math.pi` 를 쓰세요.)
```
circle_area(1)    → 3.14
circle_area(2)    → 12.57
circle_area(10)   → 314.16
circle_area(0)    → 0.0
```
> 힌트: `round(math.pi * r ** 2, 2)`

### 2. `days_until(today, target)` — 며칠 남았을까 (★★)
`"YYYY-MM-DD"` 형식 문자열 두 개를 받아, `today` 부터 `target` 까지 **며칠**인지 정수로 돌려주세요. `target` 이 이미 지난 날이면 음수예요.
```
days_until("2026-12-15", "2026-12-25")   → 10
days_until("2026-12-15", "2026-12-15")   → 0
days_until("2026-12-25", "2026-12-15")   → -10
days_until("2026-12-30", "2027-01-02")   → 3     (해가 바뀌어도 OK)
days_until("2028-02-28", "2028-03-01")   → 2     (2028년은 윤년이라 2월 29일이 있어요)
```
> 힌트: `date.fromisoformat(...)` 으로 날짜로 바꾼 뒤, `(target - today).days`

### 3. `file_extension(filename)` — 확장자 알아내기 (★★)
파일 이름의 **확장자**를 점(`.`) 없이, **소문자**로 돌려주세요. 확장자가 없으면 빈 문자열 `""` 이에요. 점이 여러 개면 **마지막** 것이 확장자예요.
```
file_extension("report.pdf")        → "pdf"
file_extension("PHOTO.JPG")         → "jpg"
file_extension("archive.tar.gz")    → "gz"
file_extension("README")            → ""
```
> 힌트: `os.path.splitext(filename)` 는 `("archive.tar", ".gz")` 처럼 돌려줘요. 두 번째 값에서 앞의 점을 떼세요 (`[1:]`).

### 4. `best_student(path)` — 최고 점수 학생 (★★★) *(Day 17 복습)*
`path` 는 `{"철수": 80, "영희": 95}` 같은 **JSON 파일**이에요. 점수가 가장 높은 학생의 **이름**을 돌려주세요.
- 학생이 한 명도 없는 파일(`{}`)이면 `None` 을 돌려줘요.
- 파일이 없으면(`FileNotFoundError`) 역시 `None` 을 돌려줘요.
- 동점은 나오지 않는다고 가정해요.
```
# scores.json 의 내용: {"철수": 80, "영희": 95, "민수": 70}
best_student("scores.json")      → "영희"
# one.json 의 내용: {"하나": 50}
best_student("one.json")         → "하나"
# empty.json 의 내용: {}
best_student("empty.json")       → None
best_student("없는파일.json")     → None
```
> 힌트: `with open(path, encoding="utf-8") as f: data = json.load(f)` 로 딕셔너리를 얻고, `max(data, key=data.get)` 로 값이 가장 큰 키를 찾아요. 빈 딕셔너리에 `max` 를 쓰면 `ValueError` 가 나니 먼저 비었는지 확인하세요.

---

## 3. 다 풀었다면
`solution.py`에서 모범 답안과 비교해 보세요. 다른 방법으로 풀었어도 결과가 같으면 정답이에요.
다음 시간(Day 19)에는 람다와 `map` / `filter` / `zip` 을 배웁니다.
