# 13세트: 2문제 (하루치)

`solution13.py` 파일의 각 함수 안에 있는 `pass`를 지우고 코드를 작성하세요.
**`test_set13.py`(채점 파일)는 고치지 마세요.**

오늘은 **스택과 큐**를 한 번 더 연습해요. 둘 다 그냥 리스트로 만들 수 있어요.
```python
st = []
st.append(1)      # 스택에 넣기 (맨 뒤에 추가)
st.append(2)
st[-1]            # 2   (맨 위 = 맨 뒤 값 확인, 꺼내지는 않아요)
st.pop()          # 2   (맨 뒤에서 꺼내기: 나중에 넣은 게 먼저 나와요)

q = [1, 2, 3]
q.pop(0)          # 1   (맨 앞에서 꺼내기: 먼저 넣은 게 먼저 나와요 = 큐)
```
> 스택: 마지막에 넣은 것이 먼저 나와요 (쌓아 둔 접시). 큐: 먼저 온 사람이 먼저 나가요 (줄 서기).
> 빈 리스트에서 `pop()`을 하면 에러가 나니까, 꺼내기 전에 `if st:` (비어 있지 않은지)로 확인하세요.

---

### 1. `remove_pairs(s)` — 짝꿍 지우기 (난이도: 쉬움~보통)
문자열 `s`에서 **바로 옆에 붙은 같은 글자 두 개**를 지우는 일을 더 이상 지울 게 없을 때까지 반복해요. 남은 문자열을 돌려주세요. 다 지워지면 빈 문자열 `""`을 돌려주세요.
```
remove_pairs("abba")      → ""       # "bb" 지우면 "aa", 또 지우면 ""
remove_pairs("abc")       → "abc"    # 지울 게 없어요
remove_pairs("aabbc")     → "c"
remove_pairs("abccba")    → ""       # cc → bb → aa 순서로 모두 사라져요
remove_pairs("aaa")       → "a"      # aa를 지우면 a 하나가 남아요
remove_pairs("")          → ""
```
> 힌트: 글자를 하나씩 보면서 **스택**(리스트)에 쌓아요. 새 글자가 스택의 맨 위 글자와 같으면 짝이 맞으니 맨 위를 `pop()`으로 꺼내고(새 글자도 버려요), 다르면 `append`해요.
> ```python
> st = []
> for ch in s:
>     if st and st[-1] == ch:   # 스택이 비어 있지 않고, 맨 위가 같은 글자면
>         st.pop()
>     else:
>         st.append(ch)
> return "".join(st)            # 남은 글자를 이어 붙여요
> ```
> 위 코드가 거의 정답이에요. `"abba"`를 한 글자씩 따라가 보세요: [a] → [a, b] → [a] → [].

### 2. `queue_ops(commands)` — 줄 서기 명령 처리 (난이도: 쉬움)
빈 큐에서 시작해서 `commands`(문자열 리스트)를 차례로 처리해요. 명령은 두 가지예요.
- `"push 숫자"`: 그 정수를 큐의 **맨 뒤**에 넣어요.
- `"pop"`: 큐의 **맨 앞** 값을 꺼내요. 큐가 비어 있으면 `-1`을 꺼낸 것으로 해요.

`pop` 명령마다 꺼낸 값을 순서대로 모아 **리스트**로 돌려주세요. (`pop`이 하나도 없으면 `[]`)
```
queue_ops(["push 1", "push 2", "pop", "pop", "pop"])   → [1, 2, -1]
queue_ops(["pop"])                                      → [-1]
queue_ops(["push 5", "push -3", "pop", "push 7", "pop", "pop"])   → [5, -3, 7]
queue_ops(["push 9"])                                   → []
queue_ops([])                                           → []
```
> 힌트: 명령 문자열은 `split()`으로 나눌 수 있어요. `"push 5".split()`은 `["push", "5"]`예요. 숫자는 `int("5")`로 바꿔요.
> ```python
> q = []
> result = []
> for cmd in commands:
>     parts = cmd.split()
>     if parts[0] == "push":
>         q.append(int(parts[1]))
>     else:                      # "pop"
>         if q:
>             result.append(q.pop(0))
>         else:
>             result.append(-1)
> return result
> ```
> 위 코드가 거의 정답이에요. 첫 번째 예시로 `q`와 `result`가 어떻게 변하는지 종이에 적어 보세요.
