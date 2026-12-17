# 17세트 모범 답안 (다 풀고 나서 확인하세요)


def capitalize_words(s):
    words = s.split(' ')
    result = []
    for w in words:
        result.append(w[:1].upper() + w[1:])
    return ' '.join(result)


def caesar(s, k):
    result = ''
    for c in s:
        if c == ' ':
            result += ' '
        else:
            num = ord(c) - ord('a')
            num = (num + k) % 26
            result += chr(num + ord('a'))
    return result
