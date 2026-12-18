# 18세트: 2문제 (하루치)

`solution18.py` 파일의 각 함수 안에 있는 `pass`를 지우고 코드를 작성하세요.
**`test_set18.py`(채점 파일)는 고치지 마세요.**

오늘은 **리스트**를 연습해요. 리스트는 `for`로 값을 하나씩 꺼내 볼 수 있고, `sum()`, `len()` 같은 내장 함수도 쓸 수 있어요. 또 `nums[i]`와 `nums[i - 1]`처럼 **바로 앞 값과 비교**하는 방법도 오늘 익혀 봐요.

---

### 1. `count_above_average(nums)` — 평균보다 큰 수 세기 (난이도: 쉬움)
정수 리스트 `nums`가 있어요. **평균보다 큰** 수가 몇 개인지 돌려주세요. 평균과 **같은** 수는 세지 않아요. `nums`가 빈 리스트(`[]`)이면 `0`을 돌려주세요.
```
count_above_average([1, 2, 3, 4, 5])   → 2     # 평균 3, 4와 5가 더 큼
count_above_average([10, 10, 10])      → 0     # 평균 10, 같은 수는 세지 않음
count_above_average([1, 2])            → 1     # 평균 1.5, 2만 더 큼
count_above_average([5])               → 0
count_above_average([])                → 0
```
> 힌트: 먼저 평균을 구하고(`sum(nums) / len(nums)`), 리스트를 `for`로 돌면서 평균보다 큰 수가 나올 때마다 `count`를 1씩 늘려요.
> ```python
> if len(nums) == 0:
>     return 0                       # 빈 리스트는 0으로 끝!
> avg = sum(nums) / len(nums)        # 평균 구하기
> count = 0
> for x in nums:
>     if x > avg:                    # 같은 수는 세지 않으니 > 만 써요
>         count += 1
> return count
> ```
> 위 코드가 거의 정답이에요. `[1, 2]`일 때 `avg`가 `1.5`가 되는 것을 `print`로 확인해 보세요.

### 2. `longest_increasing_run(nums)` — 가장 길게 계속 커지는 구간 (난이도: 쉬움~보통)
정수 리스트 `nums`에서, **바로 앞의 수보다 계속 커지는** 연속된 구간 중 **가장 긴 구간의 길이**를 돌려주세요. 같은 수가 이어지면(`3, 3`) 커진 것이 아니라서 구간이 끊겨요. 수가 하나만 있어도 길이는 `1`이에요. `nums`가 빈 리스트이면 `0`을 돌려주세요.
```
longest_increasing_run([1, 2, 3, 1, 2])        → 3     # 1, 2, 3
longest_increasing_run([5, 4, 3, 2, 1])        → 1     # 계속 작아지니 하나씩
longest_increasing_run([1, 1, 1])              → 1     # 같은 수는 커진 게 아님
longest_increasing_run([1, 3, 5, 7])           → 4     # 전부
longest_increasing_run([2, 4, 1, 2, 3, 4, 0])  → 4     # 1, 2, 3, 4
longest_increasing_run([7])                    → 1
longest_increasing_run([])                     → 0
```
> 힌트: "지금까지 이어진 길이" `current`와 "가장 길었던 길이" `best` 두 개를 들고 가요. 두 번째 수부터 바로 앞 수와 비교해서, 커졌으면 `current`를 1 늘리고, 아니면 `current`를 `1`로 되돌려요. 매번 `best`도 갱신하세요.
> ```python
> if len(nums) == 0:
>     return 0
> best = 1
> current = 1
> for i in range(1, len(nums)):       # 1번째 칸부터 끝까지
>     if nums[i] > nums[i - 1]:       # 바로 앞 수보다 커졌나?
>         current += 1
>     else:
>         current = 1                 # 끊겼으니 다시 1부터
>     if current > best:
>         best = current
> return best
> ```
> 위 코드가 거의 정답이에요. `[2, 4, 1, 2, 3, 4, 0]`에서 `current`가 `1 → 2 → 1 → 2 → 3 → 4 → 1`로 바뀌는 과정을 손으로 따라가 보세요.
