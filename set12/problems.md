# 12세트: 2문제 (하루치)

`solution12.py` 파일의 각 함수 안에 있는 `pass`를 지우고 코드를 작성하세요.
**`test_set12.py`(채점 파일)는 고치지 마세요.**

오늘은 **정렬과 key**를 연습해요. "무엇을 기준으로 줄 세울까?"를 정하는 게 `key`예요.
```python
sorted([3, -1, 2], key=abs)                 # [-1, 2, 3]   (절댓값이 작은 순서)
min([3, -1, 2], key=abs)                    # -1           (절댓값이 가장 작은 값)
sorted(["bb", "a", "ccc"], key=len)         # ["a", "bb", "ccc"]  (길이 순서)
sorted([("a", 2), ("b", 1)], key=lambda p: p[1])   # [("b", 1), ("a", 2)]  (두 번째 값 기준)
```
> 기준을 **여러 개** 쓰고 싶으면 `key`가 튜플을 돌려주게 하세요. 튜플은 앞에서부터 차례로 비교해요.
> `(1, "b") < (1, "c")` 는 `True`예요. 앞이 같으면 뒤를 보거든요.

---

### 1. `closest_to_zero(nums)` — 0에 가장 가까운 수 (난이도: 쉬움)
정수 리스트 `nums`(비어 있지 않아요)에서 **0에 가장 가까운 수**를 돌려주세요.
- 0과의 거리가 같은 수가 둘이면(예: `-2`와 `2`) **더 큰 수(양수)**를 돌려주세요.
```
closest_to_zero([3, -2, 5])      → -2    # 거리: 3, 2, 5 → -2가 가장 가까워요
closest_to_zero([-2, 2])         → 2     # 거리가 같으면 양수
closest_to_zero([0, 5])          → 0
closest_to_zero([-7])            → -7
closest_to_zero([4, -1, 1])      → 1     # -1과 1의 거리가 같으니 1
closest_to_zero([-3, -1, -4])    → -1
```
> 힌트: 0과의 거리는 `abs(x)`(절댓값)예요. `for`로 하나씩 보면서 "지금까지 가장 가까운 수"를 `best`에 기억해 둬요.
> ```python
> best = nums[0]
> for x in nums:
>     if abs(x) < abs(best):          # 더 가까우면 바꿔요
>         best = x
>     elif abs(x) == abs(best) and x > best:   # 거리가 같으면 더 큰 수로
>         best = x
> return best
> ```
> 위 코드가 거의 정답이에요. `[-2, 2]`로 한 칸씩 따라가 보세요. (`min(nums, key=lambda x: (abs(x), -x))` 한 줄로도 쓸 수 있어요)

### 2. `rank_students(students)` — 성적순으로 이름 나열 (난이도: 쉬움~보통)
`students`는 `(이름, 점수)` 튜플의 리스트예요. 이름은 영어 소문자 문자열, 점수는 정수예요. 아래 기준으로 줄 세운 **이름만** 리스트로 돌려주세요.
1. **점수가 높은 학생**이 먼저
2. 점수가 같으면 **이름이 사전순**으로 빠른 학생이 먼저
```
rank_students([("kim", 90), ("lee", 85), ("park", 90)])   → ["kim", "park", "lee"]
rank_students([("bob", 70), ("amy", 70)])                 → ["amy", "bob"]    # 점수가 같으면 이름순
rank_students([("zed", 0)])                               → ["zed"]
rank_students([])                                         → []
```
> 힌트: 정렬 기준이 "점수는 큰 순서, 이름은 사전순"이라 방향이 달라요. 점수에 **마이너스**를 붙이면 큰 점수가 앞으로 와요.
> ```python
> ordered = sorted(students, key=lambda s: (-s[1], s[0]))
> ```
> `s[0]`은 이름, `s[1]`은 점수예요. 정렬이 끝나면 `for`로 이름(`s[0]`)만 새 리스트에 담아 돌려주세요.
> ```python
> names = []
> for s in ordered:
>     names.append(s[0])
> return names
> ```
