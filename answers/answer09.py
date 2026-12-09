# 9세트 모범 답안 (다 풀고 나서 확인하세요)


def is_palindrome(s):
    t = s.replace(" ", "").lower()
    return t == t[::-1]


def compress(s):
    if s == "":
        return ""
    result = ""
    cur = s[0]
    cnt = 1
    for c in s[1:]:
        if c == cur:
            cnt += 1
        else:
            result += cur + str(cnt)
            cur = c
            cnt = 1
    result += cur + str(cnt)
    return result
