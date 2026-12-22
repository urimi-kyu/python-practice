# 17세트: 2문제
# 문제 설명은 problems.md 를 보세요.
# 각 함수의 `pass`를 지우고 코드를 작성하면 됩니다.


def capitalize_words(s):
    """1. 각 단어의 첫 글자만 대문자로 (예: "hello world" -> "Hello World")"""
    answer = []
    for word in s.split():
        k = word[0].upper() + word[1:]
        answer.append(k)
    return " ".join(answer)


def caesar(s, k):
    """2. 소문자를 알파벳 순서로 k칸 밀기, 공백은 그대로 (예: "xyz", 3 -> "abc")"""
    answer = ""
    for ch in s:
        if ch == " ":
            answer += " "
        else:
            answer += chr(ord('a')+ ((ord(ch) - ord('a') + k) % 26))
    return answer
