# 20세트 모범 답안 (다 풀고 나서 확인하세요)


def reverse_each_word(s):
    result = []
    for word in s.split(" "):
        result.append(word[::-1])
    return " ".join(result)


def longest_word(sentence):
    best = ""
    for word in sentence.split(" "):
        if len(word) > len(best):
            best = word
    return best
