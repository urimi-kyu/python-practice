# Day 12 — 중첩 자료구조

> 예상 시간 **약 30분** (개념 10분 + 문제 20분)
> 난이도: ★★☆☆☆

## 오늘의 목표
- 리스트 안의 딕셔너리, 딕셔너리 안의 딕셔너리를 `[ ]` 로 차례차례 꺼낼 수 있다.
- 리스트 속 딕셔너리를 `for` 와 컴프리헨션으로 훑을 수 있다.
- 딕셔너리 안에 리스트를 모아 담는 "그룹 묶기" 패턴을 쓸 수 있다.

---

## 1. 개념 정리 (10분)

### 리스트 안의 딕셔너리
실제 데이터는 "한 사람의 정보 = 딕셔너리", "여러 사람 = 리스트" 모양이 많아요.
```python
students = [
    {"name": "민수", "score": 80},
    {"name": "지연", "score": 95},
]
print(students[1])             # {'name': '지연', 'score': 95}
print(students[1]["name"])     # 지연   ← 바깥 [ ] 부터 순서대로 꺼내요

for s in students:
    print(s["name"], s["score"])
```

### 딕셔너리 안의 딕셔너리
```python
data = {"user": {"profile": {"age": 20}}}
print(data["user"]["profile"]["age"])    # 20
```
`[ ]` 를 **왼쪽부터 한 겹씩** 벗겨 내는 느낌이에요. 중간에 없는 키가 있으면 `KeyError` 가 나요.

### 안전하게 꺼내기 — `in` 과 `.get()`
```python
user = {"name": "민수"}
print("age" in user)            # False
print(user.get("age"))          # None   (없어도 오류 없음)
print(user.get("age", 0))       # 0      (없으면 기본값)
```
값이 `dict` 인지 확인할 땐 `isinstance(값, dict)` 를 써요.
```python
print(isinstance({"a": 1}, dict))   # True
print(isinstance(20, dict))         # False
```

### 컴프리헨션과 합치기
```python
print([s["name"] for s in students])                    # ['민수', '지연']
print([s["name"] for s in students if s["score"] >= 90])  # ['지연']
print(sum(s["score"] for s in students))                # 175
```

### 그룹 묶기 — 딕셔너리 안에 리스트 모으기
"같은 종류끼리 모으기"는 `{키: [값, 값, ...]}` 모양으로 만들어요.
```python
pets = [("개", "초코"), ("고양이", "나비"), ("개", "보리")]
groups = {}
for kind, name in pets:
    if kind not in groups:      # 처음 보는 종류면 빈 리스트부터 만들고
        groups[kind] = []
    groups[kind].append(name)   # 그 리스트에 추가
print(groups)    # {'개': ['초코', '보리'], '고양이': ['나비']}
```
`groups.setdefault(kind, []).append(name)` 처럼 한 줄로 줄일 수도 있어요.

### 주의 — 안쪽 리스트·딕셔너리는 "같은 물건"을 가리켜요
```python
a = [[0] * 2] * 2      # ❌ 안쪽 리스트가 같은 물건 2개
a[0][0] = 9
print(a)               # [[9, 0], [9, 0]]
b = [[0] * 2 for _ in range(2)]   # ✅ 컴프리헨션으로 따로따로 만들기
```

### 복습 — 컴프리헨션 (Day 11)
`[식 for 변수 in 반복가능한것 if 조건]` 은 오늘도 계속 써요. 조건은 맨 뒤!

---

## 2. 오늘의 문제 (20분)

`practice.py`를 열어 각 함수의 `pass`를 지우고 코드를 작성하세요.
다 쓰고 `practice.py`를 실행하면 문제별로 ✅ / ❌가 나와요.
**값을 `print`하지 말고 `return`으로 돌려주세요.**

### 1. `total_score(students)` — 점수 합계 (★)
`{"name": 이름, "score": 점수}` 딕셔너리들의 리스트 `students`를 받아 **점수의 합**을 돌려주세요. 비어 있으면 `0` 이에요.
```
total_score([{"name": "민수", "score": 80}, {"name": "지연", "score": 95}])   → 175
total_score([{"name": "철수", "score": 70}, {"name": "영희", "score": 80}, {"name": "보라", "score": 90}])   → 240
total_score([{"name": "a", "score": 0}])   → 0
total_score([])                            → 0
```
> 힌트: `sum(s["score"] for s in students)` 또는 `for` 문으로 누적해도 돼요.

### 2. `passed_names(students, cut)` — 합격자 이름 (★★) *(Day 11 복습)*
`students` 중 점수가 `cut` **이상**인 학생의 **이름만** 원래 순서대로 리스트로 돌려주세요. 없으면 `[]` 이에요.
```
students = [{"name": "민수", "score": 80}, {"name": "지연", "score": 95}, {"name": "철수", "score": 60}]
passed_names(students, 80)    → ["민수", "지연"]
passed_names(students, 96)    → []
passed_names(students, 0)     → ["민수", "지연", "철수"]
passed_names([], 50)          → []
```
> 힌트: 컴프리헨션 뒤쪽에 `if s["score"] >= cut` 을 붙여요.

### 3. `group_by_city(people)` — 도시별로 이름 묶기 (★★)
`{"name": 이름, "city": 도시}` 딕셔너리들의 리스트 `people`을 받아 **{도시: [이름, ...]}** 딕셔너리를 돌려주세요. 이름은 입력에 나온 순서대로 담아요.
```
group_by_city([{"name": "민수", "city": "서울"}, {"name": "지연", "city": "부산"}, {"name": "철수", "city": "서울"}])
    → {"서울": ["민수", "철수"], "부산": ["지연"]}
group_by_city([{"name": "영희", "city": "대구"}])
    → {"대구": ["영희"]}
group_by_city([{"name": "a", "city": "x"}, {"name": "b", "city": "x"}])
    → {"x": ["a", "b"]}
group_by_city([])
    → {}
```
> 힌트: 위 "그룹 묶기" 예제와 똑같은 패턴이에요. 키가 없으면 빈 리스트부터 만들어요.

### 4. `deep_get(data, keys, default=None)` — 깊은 곳의 값 꺼내기 (★★★)
중첩 딕셔너리 `data` 에서 리스트 `keys` 의 키를 **차례대로** 따라가 값을 돌려주세요. 중간에 키가 없거나, 따라가는 도중 값이 딕셔너리가 아니면 `default` 를 돌려줘요. `keys` 가 비어 있으면 `data` 자체를 돌려줘요.
```
data = {"user": {"profile": {"age": 20}, "name": "민수"}}
deep_get(data, ["user", "profile", "age"])            → 20
deep_get(data, ["user", "name"])                      → "민수"
deep_get(data, ["user", "email"])                     → None
deep_get(data, ["user", "email"], "없음")             → "없음"
deep_get(data, ["user", "profile", "age", "year"], -1) → -1   (age 는 20 이라 딕셔너리가 아니에요)
deep_get(data, [])                                    → data 전체
```
> 힌트: `current = data` 에서 시작해 `for key in keys:` 로 한 겹씩 내려가요. 매번 `isinstance(current, dict) and key in current` 를 확인하세요.

---

## 3. 다 풀었다면
`solution.py`에서 모범 답안과 비교해 보세요. 다른 방법으로 풀었어도 결과가 같으면 정답이에요.
다음 시간(Day 13)에는 정렬(`sorted`, `key`)을 배웁니다.
