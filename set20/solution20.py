# 20세트: 2문제
# 문제 설명은 problems.md 를 보세요.
# 각 함수의 `pass`를 지우고 코드를 작성하면 됩니다.


def reverse_each_word(s):
    """1. 각 단어의 글자 순서를 뒤집기 (예: "hello world" -> "olleh dlrow")"""
    list_s = s.split()
    k = []
    for word in list_s:
        k.append(word[::-1])
    return " ".join(k)


def longest_word(sentence):
    """2. 가장 긴 단어 찾기, 동률이면 먼저 나온 단어 (예: "hi hello hey world" -> "hello")"""
    sentence = list(sentence.split())
    max = 0
    answer = ""
    for word in sentence:
        k = 0
        for ch in word:
            k += 1
        if k > max:
            answer = word
            max = k
    return answer
