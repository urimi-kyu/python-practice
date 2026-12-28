# Day 07 — 2차원 리스트 만들기, 행·열 접근, 얕은 복사의 함정

> 예상 시간 **약 30분** (개념 10분 + 문제 20분)
> 난이도: ★★☆☆☆
> 이번 주 알고리즘 유형: **구현·시뮬레이션** (백준 2563 색종이, 2578 빙고를 풀기 전 준비운동)

## 오늘의 목표
- `[[0] * m for _ in range(n)]`로 **n행 m열** 격자를 안전하게 만든다.
- `grid[행][열]` 순서와 `len(grid)`(행 수), `len(grid[0])`(열 수)를 헷갈리지 않는다.
- `[[0]*m]*n`과 얕은 복사(`copy`)의 **함정**을 알고, 격자를 복사할 때 쓸 방법을 고른다.

---

## 1. 개념 정리 (10분)

### 2차원 리스트 만들기
```python
n, m = 2, 3                          # 2행 3열
grid = [[0] * m for _ in range(n)]
print(grid)                          # [[0, 0, 0], [0, 0, 0]]
grid[0][1] = 7                       # 0행 1열만 바뀜
print(grid)                          # [[0, 7, 0], [0, 0, 0]]
```
- `grid[r][c]`는 **r행 c열**이에요. 행(r)이 먼저예요. `len(grid)`는 행 수, `len(grid[0])`은 열 수예요.

### 절대 이렇게 만들면 안 돼요
```python
bad = [[0] * 3] * 2                  # 같은 행 리스트를 2번 "가리키는" 것뿐이에요
bad[0][1] = 7
print(bad)                           # [[0, 7, 0], [0, 7, 0]]   두 행이 같이 바뀜!
print(bad[0] is bad[1])              # True   같은 리스트예요
```
- `[0] * 3`처럼 **숫자·문자열**은 곱해도 괜찮지만, **리스트 안에 리스트**를 `*`로 복제하면 모두 같은 리스트예요. 그래서 바깥은 꼭 `for _ in range(n)`으로 **매번 새로** 만들어요.

### 입력으로 격자 받기
```python
import sys
input = sys.stdin.readline
n, m = map(int, input().split())
grid = [list(map(int, input().split())) for _ in range(n)]   # 숫자 격자
board = [list(input().rstrip()) for _ in range(n)]           # "..#." 같은 글자 격자 (한 글자씩 리스트로)
```

### 훑기와 변형
```python
grid = [[1, 2, 3], [4, 5, 6]]
for row in grid:                         # 행 하나씩
    print(sum(row))                      # 6, 15   (행의 합)
for r in range(len(grid)):               # 좌표가 필요할 때
    for c in range(len(grid[0])):
        pass
total = sum(sum(row) for row in grid)    # 21   전체 합
biggest = max(max(row) for row in grid)  # 6    전체 최댓값
doubled = [[x * 2 for x in row] for row in grid]   # [[2, 4, 6], [8, 10, 12]]   새 격자
flat = [x for row in grid for x in row]            # [1, 2, 3, 4, 5, 6]         한 줄로 펴기
```
- 안쪽 리스트 컴프리헨션은 **바깥 for가 앞, 안쪽 for가 뒤**로 읽어요(`for row in grid` → `for x in row`).

### 복사: 얕은 복사 vs 깊은 복사
```python
a = [[1, 2], [3, 4]]
b = a.copy()                             # 얕은 복사 (a[:], list(a)도 같아요)
b[0][0] = 99
print(a)                                 # [[99, 2], [3, 4]]   a도 바뀜! 안쪽 행은 공유해요

c = [row[:] for row in a]                # 행마다 복사 → 격자 복사의 정석 (빠르고 간단)
c[0][0] = -1
print(a[0][0])                           # 99   a는 그대로

import copy
d = copy.deepcopy(a)                     # 깊은 복사: 뭐가 들어 있든 전부 새로 복사 (조금 느려요)
```
- 격자 복사는 **`[row[:] for row in grid]`** 를 기본으로 쓰세요. 안쪽이 숫자·문자열뿐이면 충분해요.
- `b = a`는 복사가 아니라 **같은 리스트에 이름을 하나 더 붙인 것**이에요.

> 시간 복잡도 팁: `grid[r][c]` 한 칸 접근은 **O(1)**이지만, 격자를 한 번 복사하거나 `deepcopy`하는 건 **O(N×M)**이에요. 시뮬레이션에서 **반복문 안에서 매번** 격자를 복사하면 (횟수 × N × M)이 돼서 느려져요. 꼭 필요한 때만 복사하세요. 또 `(r, c) in 리스트`는 O(N)이라, 많이 확인해야 하면 `set`에 좌표를 담아 두세요.

### 복습: 정렬 key *(Day 01)*, enumerate *(Day 06)*
```python
rows = [[5, 1], [2, 2], [4, 0]]
sorted(range(len(rows)), key=lambda i: sum(rows[i]))                 # [2, 1, 0]   합이 작은 행의 번호 순
sorted(enumerate(rows), key=lambda t: (-sum(t[1]), t[0]))            # 합이 큰 순, 같으면 번호 순
```

### 패턴 정리
| 하고 싶은 일 | 쓰는 것 |
|---|---|
| n행 m열을 0으로 | `[[0] * m for _ in range(n)]` |
| 행 수 / 열 수 | `len(grid)` / `len(grid[0])` |
| 숫자 격자 입력 | `[list(map(int, input().split())) for _ in range(n)]` |
| 글자 격자 입력 | `[list(input().rstrip()) for _ in range(n)]` |
| 전체 합 / 최댓값 | `sum(sum(row) for row in grid)` / `max(max(row) for row in grid)` |
| 격자 복사 | `[row[:] for row in grid]` |
| 한 줄로 펴기 | `[x for row in grid for x in row]` |
| 두 격자의 같은 칸끼리 | `for ra, rb in zip(a, b):` → `for x, y in zip(ra, rb):` |

---

## 2. 오늘의 문제 (20분)

`practice.py`를 열어 각 함수의 `pass`를 지우고 코드를 작성하세요.
다 쓰고 `practice.py`를 실행하면 문제별로 ✅ / ❌가 나와요.
실행 방법: 터미널에서 `python3 cote/day07/practice.py`

### 1. `make_grid(n, m, value)` — 격자 만들기 (★)
`n`행 `m`열이고 모든 칸이 `value`인 2차원 리스트를 만들어 돌려주세요. **행끼리 서로 영향을 주면 안 돼요**(한 칸을 바꿨을 때 다른 행이 같이 바뀌면 오답이에요).
```
make_grid(2, 3, 0)   → [[0, 0, 0], [0, 0, 0]]
make_grid(1, 2, "#") → [["#", "#"]]
make_grid(0, 5, 1)   → []
```
> 힌트: `[[value] * m for _ in range(n)]`. 바깥에 `* n`을 쓰면 안 돼요.

### 2. `add_grids(a, b)` — 행렬 더하기 (★★)
같은 크기의 두 격자 `a`, `b`를 **같은 칸끼리 더한** 새 격자를 돌려주세요. `a`와 `b`는 바꾸지 마세요.
```
add_grids([[1, 2], [3, 4]], [[10, 20], [30, 40]])   → [[11, 22], [33, 44]]
add_grids([[5]], [[-5]])                            → [[0]]
add_grids([[1, 2, 3]], [[1, 1, 1]])                 → [[2, 3, 4]]
add_grids([], [])                                   → []
```
> 힌트: 행끼리 `zip(a, b)`로 짝짓고, 그 안에서 칸끼리 `zip(ra, rb)`로 한 번 더 짝지으세요. 컴프리헨션 두 겹이면 한 줄로 돼요.

### 3. `mirror(grid)` — 좌우 뒤집기 (★★)
각 행을 **좌우로 뒤집은 새 격자**를 돌려주세요. **원래 `grid`는 바뀌면 안 돼요**(얕은 복사 함정에 주의!).
```
mirror([[1, 2, 3], [4, 5, 6]])   → [[3, 2, 1], [6, 5, 4]]
mirror([["a", "b"]])             → [["b", "a"]]
mirror([[7]])                    → [[7]]
mirror([])                       → []
```
> 힌트: `[row[::-1] for row in grid]`는 행마다 새 리스트를 만들어요. `grid.reverse()`나 `row.reverse()`는 **원본을 바꾸고** `None`을 돌려주니 쓰지 마세요.

### 4. `rank_rows(grid)` — 합이 큰 행부터 번호 매기기 (★★★) *(Day 01·06 복습)*
각 행의 합을 구해, **합이 큰 행부터 행 번호(0부터)** 를 차례로 담은 리스트를 돌려주세요. 합이 같으면 **번호가 작은 행이 먼저**예요.
```
rank_rows([[1, 2], [5, 5], [3, 0]])         → [1, 0, 2]      합: 3, 10, 3 → 1번(10), 0번(3), 2번(3)
rank_rows([[4], [4], [9]])                  → [2, 0, 1]
rank_rows([[-1, -1], [0, -5], [-3, 0]])     → [0, 2, 1]      합: -2, -5, -3 (-2가 가장 커요)
rank_rows([])                               → []
```
> 힌트: `sorted(range(len(grid)), key=lambda i: (-sum(grid[i]), i))`처럼 번호를 정렬하세요. `enumerate(grid)`로 `(번호, 행)`을 만들어 정렬해도 돼요. 정렬은 안정 정렬이라 같은 합이면 원래(번호) 순서가 유지되지만, 명시적으로 `i`를 key에 넣으면 더 안전해요.

---

## 3. 다 풀었다면
`solution.py`에서 모범 답안과 비교해 보세요. 다른 방법으로 풀었어도 결과가 같으면 정답이에요.
그다음 백준 **2563 색종이**(100×100 격자를 `[[0]*100 for _ in range(100)]`로 만들고 칠해진 칸 세기: 1번 문제의 응용), **2578 빙고**(격자 칸을 찾아 표시하고 줄 검사: 행·열 접근 연습)를 풀어 보세요. 이미 푼 문제라면 건너뛰어도 돼요.
