# 11세트: 2문제 (하루치)

`solution11.py` 파일의 각 함수 안에 있는 `pass`를 지우고 코드를 작성하세요.
**`test_set11.py`(채점 파일)는 고치지 마세요.**

오늘은 **딕셔너리**를 다시 연습해요. 딕셔너리는 `{이름: 값}`처럼 **짝**으로 저장하는 상자예요. 센 횟수를 적어 두기에 딱 좋아요.

```python
d = {}
d["apple"] = 1            # 새로 넣기
d["apple"] = d["apple"] + 1   # 값 바꾸기 → {"apple": 2}
"apple" in d              # True  (키가 있는지 확인)
"pear" in d               # False
d.get("pear", 0)          # 0     (없으면 기본값 0을 돌려줘요)
```

---

### 1. `count_words(words)` — 단어별 개수 세기 (난이도: 쉬움)

문자열 리스트 `words`가 주어져요. **각 단어가 몇 번 나왔는지** 세어서 딕셔너리 `{단어: 횟수}`로 돌려주세요. (딕셔너리는 순서가 달라도 같은 것으로 쳐요)

```
count_words(["a", "b", "a"])              → {"a": 2, "b": 1}
count_words(["x", "x", "x"])              → {"x": 3}
count_words(["cat", "dog", "cat", "bird"]) → {"cat": 2, "dog": 1, "bird": 1}
count_words([])                           → {}
```

> 힌트: 빈 딕셔너리 `count = {}`를 만들어요. 단어를 하나씩 보면서
>
> - 이미 `count` 안에 있으면(`w in count`) 값에 1을 더해요.
> - 없으면 `count[w] = 1`로 새로 넣어요.
>
> ```python
> count = {}
> for w in words:
>     if w in count:
>         count[w] += 1
>     else:
>         count[w] = 1
> return count
> ```
>
> 위 코드가 거의 정답이에요. `["a", "b", "a"]`로 한 칸씩 따라가 보세요. (`count[w] = count.get(w, 0) + 1` 한 줄로도 쓸 수 있어요)

### 2. `first_unique_index(s)` — 처음으로 혼자인 글자의 위치 (난이도: 쉬움~보통)

문자열 `s`에서 **딱 한 번만 나오는 글자** 중 **가장 앞에 있는 글자의 위치(인덱스, 0부터)**를 돌려주세요. 그런 글자가 없으면 `-1`을 돌려줘요. 빈 문자열도 `-1`이에요.

```
first_unique_index("abca")      → 1     # a는 2번, b는 1번(위치 1), c는 1번 → 가장 앞은 b
first_unique_index("aabb")      → -1    # 혼자인 글자가 없어요
first_unique_index("hello")     → 0     # h가 한 번만 나와요
first_unique_index("aabbc")     → 4
first_unique_index("")          → -1
```

> 힌트: 두 번에 나눠서 풀어요.
>
> 1. 먼저 1번 문제처럼 글자별 개수를 세요. (`s.count(c)`를 써도 돼요)
> 2. 그다음 `for i in range(len(s))`로 앞에서부터 하나씩 보면서, 개수가 `1`인 글자를 처음 만나면 그 `i`를 바로 `return` 해요.
>    끝까지 못 찾았다면 `return -1`이에요.
>
> ```python
> for i in range(len(s)):
>     if s.count(s[i]) == 1:
>         return i
> return -1
> ```
>
> `"abca"`에서 i = 0일 때 `s[0]`은 `"a"`, `s.count("a")`는 2라서 넘어가요. i = 1일 때는 어떻게 되는지 따라가 보세요.
