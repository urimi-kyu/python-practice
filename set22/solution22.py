# 22세트: 2문제
# 문제 설명은 problems.md 를 보세요.
# 각 함수의 `pass`를 지우고 코드를 작성하면 됩니다.


def digit_sum(s):
    """1. 문자열 속 숫자 글자 하나하나를 모두 더하기 (예: "a1b2c3" -> 6, "12" -> 3)"""
    answer = 0
    for ch in s:
        try:
            answer += int(ch)
        except:
            pass
    return answer


def sort_files(files):
    """2. "이름.확장자" 파일들을 확장자 사전순, 같으면 이름 사전순으로 정렬 (예: ["b.txt", "a.py"] -> ["a.py", "b.txt"])"""
    return sorted(files,key = lambda X: (X.split(".")[1],X.split(".")[0]))

