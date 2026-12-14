# 11세트: 2문제
# 문제 설명은 problems.md 를 보세요.
# 각 함수의 `pass`를 지우고 코드를 작성하면 됩니다.


def count_words(words):
    """1. 단어별 등장 횟수를 {단어: 횟수} 딕셔너리로 (예: ["a", "b", "a"] -> {"a": 2, "b": 1})"""
    answer = {}
    for word in words:
        answer[word] = answer.get(word,0) + 1

    return answer


def first_unique_index(s):
    """2. 딱 한 번만 나오는 글자 중 가장 앞 글자의 위치, 없으면 -1 (예: "abca" -> 1)"""
    result = {}
    ex = []
    for ch in s:
        result[ch] = result.get(ch,0) + 1
    for ch in result:
        if result[ch] == 1:
            ex.append(ch)
    for i in range(len(s)):
        if ch and ch in ex:
            return i
        else:
            return -1
