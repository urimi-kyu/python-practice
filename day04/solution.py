# Day 04 모범 답안 (다 풀고 나서 확인하세요)


def count_vowels(s):
    count = 0
    for ch in s.lower():
        if ch in "aeiou":
            count += 1
    return count


def is_palindrome(s):
    t = s.replace(" ", "").lower()
    return t == t[::-1]


def capitalize_words(sentence):
    words = sentence.split()
    result = []
    for word in words:
        result.append(word[0].upper() + word[1:].lower())
    return " ".join(result)


def compress(s):
    if s == "":
        return ""
    result = ""
    current = s[0]
    run = 1
    for ch in s[1:]:
        if ch == current:
            run += 1
        else:
            result += f"{current}{run}"
            current = ch
            run = 1
    result += f"{current}{run}"
    return result
