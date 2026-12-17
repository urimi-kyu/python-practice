# 17세트: 2문제 (하루치)

`solution17.py` 파일의 각 함수 안에 있는 `pass`를 지우고 코드를 작성하세요.
**`test_set17.py`(채점 파일)는 고치지 마세요.**

오늘은 **문자열**을 한 번 더 연습해요. 문자열은 리스트처럼 글자를 하나씩 `for`로 꺼내 볼 수 있고, `+`로 이어 붙여 새 문자열을 만들 수 있어요. 어려운 알고리즘은 없으니, **글자 하나하나를 어떻게 바꿀지**만 생각해 보세요.

---

### 1. `capitalize_words(s)` — 단어 첫 글자만 대문자로 (난이도: 쉬움)
영어 소문자와 공백(`' '`)으로만 이루어진 문자열 `s`가 있어요. **각 단어의 첫 글자만 대문자**로 바꾼 문자열을 돌려주세요. 단어는 공백 **한 칸**으로 구분되어 있고, 공백이 맨 앞이나 맨 뒤에 있거나 연속으로 나오는 경우는 없어요. `s`가 빈 문자열(`""`)이면 `""`을 돌려주세요.
```
capitalize_words("hello world")        → "Hello World"
capitalize_words("i love python")      → "I Love Python"
capitalize_words("python")             → "Python"
capitalize_words("a b c")              → "A B C"
capitalize_words("")                   → ""
```
> 힌트: 공백을 기준으로 단어를 잘라서(`split(' ')`) 단어마다 첫 글자만 바꾸고, 다시 공백으로 이어 붙이면 돼요.
> ```python
> words = s.split(' ')                 # "hello world" → ["hello", "world"]
> result = []
> for w in words:
>     result.append(w[:1].upper() + w[1:])   # 첫 글자만 대문자 + 나머지는 그대로
> return ' '.join(result)              # ["Hello", "World"] → "Hello World"
> ```
> 위 코드가 거의 정답이에요. `w[:1]`은 "맨 앞 글자 하나"(빈 문자열이어도 에러가 안 나요), `w[1:]`은 "두 번째 글자부터 끝까지"예요. `"hello"`로 `w[:1]`, `w[1:]`이 각각 무엇인지 직접 `print`해 보세요.

### 2. `caesar(s, k)` — 글자 밀기 암호 (난이도: 쉬움~보통)
영어 소문자와 공백으로만 이루어진 문자열 `s`의 **각 알파벳을 알파벳 순서상 오른쪽으로 `k`칸** 밀어서 새 문자열을 만들어요. `z`를 넘어가면 다시 `a`부터 이어져요. **공백은 그대로** 두세요. `k`는 `0` 이상 `100` 이하의 정수예요.
```
caesar("abc", 1)          → "bcd"
caesar("xyz", 3)          → "abc"        # x→a, y→b, z→c
caesar("hello world", 5)  → "mjqqt btwqi"
caesar("a b", 0)          → "a b"        # 0칸이면 그대로
caesar("az", 26)          → "az"         # 26칸이면 한 바퀴 돌아 그대로
caesar("", 7)             → ""
```
> 힌트: 글자를 숫자로 바꿔 주는 `ord('a')`(= 97)와, 숫자를 글자로 바꿔 주는 `chr(97)`(= `'a'`)을 써요. 알파벳은 모두 26개라서 **나머지 `% 26`** 로 한 바퀴 돌아가는 것을 처리해요.
> ```python
> result = ''
> for c in s:
>     if c == ' ':
>         result += ' '                       # 공백은 그대로
>     else:
>         num = ord(c) - ord('a')             # 'a'→0, 'b'→1, ..., 'z'→25
>         num = (num + k) % 26                # k칸 밀고, 26을 넘으면 처음으로
>         result += chr(num + ord('a'))       # 다시 글자로
> return result
> ```
> 위 코드가 거의 정답이에요. `'x'`, `k=3`일 때 `num`이 `23 → 26 → 0`으로 바뀌는 과정을 따라가 보세요. (`26 % 26 = 0`, 즉 `'a'`)
