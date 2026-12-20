# 20세트: 2문제 (하루치)

`solution20.py` 파일의 각 함수 안에 있는 `pass`를 지우고 코드를 작성하세요.
**`test_set20.py`(채점 파일)는 고치지 마세요.**

오늘은 **문자열**을 연습해요. 문장을 단어 단위로 다룰 때는 `split()`과 `join()`이 아주 유용해요.

```python
s = "hello world"
words = s.split(" ")       # ["hello", "world"]  (공백 기준으로 자르기)
" ".join(words)            # "hello world"       (공백으로 다시 붙이기)
"hello"[::-1]              # "olleh"             (문자열 뒤집기)
len("hello")               # 5                   (글자 수)
```

---

### 1. `reverse_each_word(s)` — 단어마다 뒤집기 (난이도: 쉬움)
문자열 `s`는 단어들이 **공백 한 칸**으로 구분되어 있고, 앞뒤에 공백은 없어요. **각 단어의 글자 순서를 뒤집고**, 단어의 순서와 공백은 그대로 둔 문자열을 돌려주세요. `s`가 빈 문자열이면 빈 문자열 `""`을 돌려주세요.
```
reverse_each_word("hello world")   → "olleh dlrow"
reverse_each_word("a bc def")      → "a cb fed"      # 한 글자 단어는 그대로
reverse_each_word("python")        → "nohtyp"       # 단어가 하나뿐일 때
reverse_each_word("abc abc")       → "cba cba"
reverse_each_word("")              → ""
```
> 힌트: `s.split(" ")`로 단어 리스트를 만들고, 빈 리스트 `result`를 준비해서 단어를 하나씩 뒤집어(`word[::-1]`) `append`해요. 마지막에 `" ".join(result)`로 붙이면 끝!
> ```python
> result = []
> for word in s.split(" "):
>     result.append(word[::-1])
> return " ".join(result)
> ```
> 위 코드가 거의 정답이에요. `"".split(" ")`은 `[""]`이라서 빈 문자열도 따로 처리하지 않아도 `""`이 나와요. `print`로 확인해 보세요.

### 2. `longest_word(sentence)` — 가장 긴 단어 찾기 (난이도: 쉬움~보통)
`sentence`는 단어들이 **공백 한 칸**으로 구분된 문장이고, 앞뒤에 공백은 없어요. **글자 수가 가장 많은 단어**를 돌려주세요. 가장 긴 단어가 여러 개이면 **문장에서 먼저 나온 단어**를 돌려주세요. `sentence`가 빈 문자열이면 `""`을 돌려주세요.
```
longest_word("I love python")        → "python"    # 길이 1, 4, 6
longest_word("cat dog bird")         → "bird"     # 길이 3, 3, 4
longest_word("abc def ghi")          → "abc"      # 길이가 모두 같으면 첫 단어
longest_word("hi hello hey world")   → "hello"    # hello와 world가 5글자 → 먼저 나온 hello
longest_word("one")                  → "one"      # 단어가 하나뿐
longest_word("")                     → ""
```
> 힌트: 가장 긴 단어를 적어 둘 변수 `best`를 `""`로 시작해요. 단어를 앞에서부터 하나씩 보면서, **지금까지의 `best`보다 "더 길 때만"**(`len(word) > len(best)`) 바꿔 주면 동률일 때는 먼저 나온 단어가 그대로 남아요. (`>=`로 쓰면 뒤에 나온 단어로 바뀌니 조심!)
> ```python
> best = ""
> for word in sentence.split(" "):
>     if len(word) > len(best):
>         best = word
> return best
> ```
> 위 코드가 거의 정답이에요. 빈 문자열은 `split(" ")` 결과가 `[""]`라서 `best`가 `""` 그대로 남아요.
