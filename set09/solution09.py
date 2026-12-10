# 9세트: 2문제
# 문제 설명은 problems.md 를 보세요.
# 각 함수의 `pass`를 지우고 코드를 작성하면 됩니다.


def is_palindrome(s):
    """1. 공백을 무시하고, 대소문자를 구분하지 않을 때 거꾸로 읽어도 같은지 (True/False)"""
    s_sort = s.replace(" ","").lower()
    if s_sort == s_sort[::-1]:
        return True
    else:
        return False


def compress(s):
    """2. 연속된 같은 글자를 '글자+횟수'로 압축한 문자열 (예: 'aaabcc' -> 'a3b1c2')"""
    answer = ""
    if s:
        cur = s[0]
        cnt = 0
        for ch in s:
            if ch == cur:
                cnt += 1
            else:
                answer += cur
                answer += str(cnt)
                cnt = 1
                cur = ch
        answer += cur
        answer += str(cnt)
        return answer
    else:
        return ""
    
