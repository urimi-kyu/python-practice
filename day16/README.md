# Day 16 — 예외 처리

> 예상 시간 **약 30분** (개념 10분 + 문제 20분)
> 난이도: ★★☆☆☆

## 오늘의 목표
- 오류가 나도 프로그램이 멈추지 않게 `try` / `except` 로 처리할 수 있다.
- `else`, `finally`, `raise` 가 각각 언제 쓰이는지 안다.
- 자주 만나는 예외(`ValueError`, `ZeroDivisionError`, `TypeError`, `KeyError`)를 구분한다.

---

## 1. 개념 정리 (10분)

### 예외란?
코드를 실행하다 문제가 생기면 파이썬이 **예외(오류)** 를 일으키고, 처리하지 않으면 프로그램이 그 자리에서 멈춰요.
```python
int("abc")      # ValueError: 숫자로 바꿀 수 없는 문자열
10 / 0          # ZeroDivisionError: 0으로 나눔
"a" + 1         # TypeError: 맞지 않는 타입끼리 연산
{"a": 1}["b"]   # KeyError: 없는 키
```

### try / except
오류가 날 수 있는 코드를 `try` 에 넣고, 오류가 나면 실행할 코드를 `except` 에 써요.
```python
try:
    n = int("abc")
except ValueError:
    n = 0
print(n)   # 0
```
- `try` 안에서 오류가 나면 **그 줄 아래는 건너뛰고** 바로 `except` 로 가요.
- 오류가 나지 않으면 `except` 는 실행되지 않아요.

### 예외 종류 고르기
```python
try:
    result = a / b
except ZeroDivisionError:      # 이 오류만 잡음
    result = None
except (TypeError, ValueError):  # 여러 종류를 한 번에 묶어서 잡음
    result = None
```
- `except:` 처럼 종류를 안 쓰면 **모든 오류**를 삼켜서 진짜 버그를 숨길 수 있어요. 가능하면 구체적으로 쓰세요.
- 오류 메시지는 `except ValueError as e:` 로 받아서 `str(e)` 로 꺼내요.

### else 와 finally
```python
try:
    n = int(text)
except ValueError:
    print("숫자가 아니에요")
else:                       # 오류가 안 났을 때만 실행
    print(n * 2)
finally:                    # 오류가 나든 안 나든 항상 마지막에 실행
    print("끝")
```

### raise — 직접 오류 일으키기
조건에 맞지 않으면 내가 직접 예외를 일으킬 수 있어요.
```python
def set_age(age):
    if age < 0:
        raise ValueError("나이는 0 이상이어야 해요")
    return age

try:
    set_age(-3)
except ValueError as e:
    print(e)    # 나이는 0 이상이어야 해요
```

### 패턴 정리
| 하고 싶은 일 | 쓰는 것 |
|---|---|
| 오류가 나면 기본값 쓰기 | `try` / `except` |
| 오류가 안 났을 때만 할 일 | `else` |
| 무조건 마무리할 일 | `finally` |
| 잘못된 입력을 알리기 | `raise ValueError("메시지")` |

---

## 2. 오늘의 문제 (20분)

`practice.py`를 열어 각 함수의 `pass`를 지우고 코드를 작성하세요.
다 쓰고 `practice.py`를 실행하면 문제별로 ✅ / ❌가 나와요.
**값을 `print`하지 말고 `return`으로 돌려주세요.**

### 1. `safe_int(text, default=0)` — 안전하게 정수로 바꾸기 (★)
문자열 `text` 를 정수로 바꿔 돌려주세요. 바꿀 수 없으면 `default` 를 돌려줘요.
```
safe_int("42")         → 42
safe_int(" 7 ")        → 7
safe_int("-5")         → -5
safe_int("abc")        → 0
safe_int("3.5")        → 0
safe_int("", -1)       → -1
```
> 힌트: `try: return int(text)` / `except ValueError: return default`.

### 2. `safe_divide(a, b)` — 안전한 나눗셈 (★★)
`a / b` 를 돌려주세요. 0으로 나누거나(`ZeroDivisionError`) 숫자가 아닌 값이 들어와서(`TypeError`) 계산할 수 없으면 `None` 을 돌려주세요.
```
safe_divide(10, 2)      → 5.0
safe_divide(7, 2)       → 3.5
safe_divide(0, 5)       → 0.0
safe_divide(1, 0)       → None
safe_divide(10, "a")    → None
```
> 힌트: `except (ZeroDivisionError, TypeError):` 로 두 종류를 한 번에 잡을 수 있어요.

### 3. `age_message(text)` — 나이 입력 검사하기 (★★)
`practice.py` 안에는 이미 `validate_age(text)` 가 만들어져 있어요. 이 함수는 올바른 나이면 정수로 돌려주고, 잘못된 입력이면 `ValueError` 를 일으켜요. (메시지: `"숫자가 아니에요"` 또는 `"나이는 0~150 사이여야 해요"`)

`age_message(text)` 는 `validate_age` 를 불러서
- 올바르면 `"20살"` 처럼 `"{나이}살"` 을 돌려주고,
- `ValueError` 가 나면 `"오류: "` 뒤에 **오류 메시지**를 붙여 돌려주세요.
```
age_message("20")     → "20살"
age_message(" 7 ")    → "7살"
age_message("abc")    → "오류: 숫자가 아니에요"
age_message("-3")     → "오류: 나이는 0~150 사이여야 해요"
age_message("200")    → "오류: 나이는 0~150 사이여야 해요"
```
> 힌트: `except ValueError as e:` 로 받고 `f"오류: {e}"`. 정상일 때의 반환은 `else:` 에 써도 좋아요.

### 4. `sum_valid(nested)` — 중첩 리스트에서 숫자만 더하기 (★★★) *(Day 15 복습)*
여러 겹으로 중첩된 리스트 `nested` 안의 값을 모두 더해 돌려주세요.
- 정수·실수는 그대로 더해요.
- 문자열은 **정수로 바꿀 수 있으면** 바꿔서 더하고, 바꿀 수 없으면 건너뛰어요.
- 숫자도 문자열도 아닌 값(`None` 등)도 건너뛰어요.
- 리스트가 나오면 그 안으로 들어가요 (재귀).
```
sum_valid([1, "2", ["x", 3, ["4"]]])   → 10
sum_valid([[1.5, "2"], "3"])           → 6.5
sum_valid(["a", None, ["b"]])          → 0
sum_valid([" 8 ", "9.5", [[]]])        → 8
sum_valid([])                          → 0
```
> 힌트: 원소가 리스트면 `total += sum_valid(원소)`, 숫자(`isinstance(원소, (int, float))`)면 그대로 더하고, 그 외에는 `try: total += int(원소)` / `except (ValueError, TypeError): pass`.

---

## 3. 다 풀었다면
`solution.py`에서 모범 답안과 비교해 보세요. 다른 방법으로 풀었어도 결과가 같으면 정답이에요.
다음 시간(Day 17)에는 파일 입출력을 배웁니다.
