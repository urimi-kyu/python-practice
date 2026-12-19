# 19세트: 2문제 (하루치)

`solution19.py` 파일의 각 함수 안에 있는 `pass`를 지우고 코드를 작성하세요.
**`test_set19.py`(채점 파일)는 고치지 마세요.**

오늘은 **딕셔너리**를 또 연습해요. 딕셔너리는 `{이름: 값}`처럼 **짝**으로 저장하는 상자라서, "무엇이 몇 번 나왔는지", "누가 얼마를 모았는지"를 적어 두기에 딱 좋아요.

```python
d = {}
d["a"] = 1                 # 새로 넣기
d["a"] = d["a"] + 1        # 값 바꾸기 → {"a": 2}
"a" in d                   # True  (키가 있는지 확인)
d.get("b", 0)              # 0     ("b"가 없으면 0을 대신 돌려줘요)
```

---

### 1. `is_anagram(a, b)` — 글자 구성이 같은 단어? (난이도: 쉬움)
두 문자열 `a`, `b`가 있어요. **글자의 종류와 개수가 똑같으면** `True`, 아니면 `False`를 돌려주세요. (순서는 달라도 돼요. 이런 관계를 애너그램이라고 불러요.) 대문자와 소문자는 **다른 글자**로 봐요. 둘 다 빈 문자열이면 `True`예요.
```
is_anagram("listen", "silent")   → True     # 글자 구성이 같음
is_anagram("abc", "abd")         → False    # c와 d가 다름
is_anagram("aab", "abb")         → False    # a, b의 개수가 다름
is_anagram("abc", "abcd")        → False    # 길이가 다름
is_anagram("Ab", "ab")           → False    # 대문자 A와 소문자 a는 다름
is_anagram("", "")               → True
```
> 힌트: 글자마다 개수를 세어 딕셔너리 두 개를 만들고, 두 딕셔너리가 같은지 `==`로 비교해요. 딕셔너리는 순서와 상관없이 짝만 같으면 `==`가 `True`예요.
> ```python
> def make_count(s):
>     count = {}
>     for ch in s:
>         if ch in count:
>             count[ch] += 1
>         else:
>             count[ch] = 1
>     return count
>
> return make_count(a) == make_count(b)
> ```
> 위 코드가 거의 정답이에요. `make_count("aab")`가 `{"a": 2, "b": 1}`이 되는 것을 `print`로 확인해 보세요. (함수 안에 함수를 두거나, 같은 반복문을 두 번 써도 괜찮아요.)

### 2. `total_by_name(records)` — 이름별로 합치기 (난이도: 쉬움~보통)
`records`는 `(이름, 금액)` 짝의 리스트예요. **같은 이름의 금액을 모두 더한** 딕셔너리를 돌려주세요. 키는 이름, 값은 금액의 합이에요. `records`가 빈 리스트이면 빈 딕셔너리 `{}`를 돌려주세요. (딕셔너리는 순서와 상관없이 비교하니까 넣는 순서는 신경 쓰지 않아도 돼요.)
```
total_by_name([("kim", 100), ("lee", 50), ("kim", 30)])   → {"kim": 130, "lee": 50}
total_by_name([("a", 5)])                                  → {"a": 5}
total_by_name([("a", 1), ("a", 2), ("a", 3)])              → {"a": 6}
total_by_name([("a", 10), ("a", -10)])                     → {"a": 0}     # 합이 0이어도 남겨요
total_by_name([])                                          → {}
```
> 힌트: 빈 딕셔너리 `totals`를 만들고, `for name, money in records:`로 한 쌍씩 꺼내요. 이미 있는 이름이면 금액을 더하고, 처음 나온 이름이면 새로 넣어요.
> ```python
> totals = {}
> for name, money in records:
>     if name in totals:
>         totals[name] += money        # 이미 있으면 더하기
>     else:
>         totals[name] = money         # 처음이면 새로 넣기
> return totals
> ```
> 위 코드가 거의 정답이에요. `totals[name] = totals.get(name, 0) + money` 한 줄로도 같은 일을 할 수 있어요.
