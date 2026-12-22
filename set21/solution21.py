# 21세트: 2문제
# 문제 설명은 problems.md 를 보세요.
# 각 함수의 `pass`를 지우고 코드를 작성하면 됩니다.


def sort_desc(line):
    """1. 공백으로 구분된 정수 문자열을 큰 수부터 정렬 (예: "3 10 2" -> "10 3 2")"""
    ex = sorted(list(map(int,line.split())),reverse= True)
    result = []
    for i in ex:
        result.append(str(i))
    return " ".join(result)


def youngest_first(lines):
    """2. "이름 나이" 줄들을 나이 어린 순으로 이름만 나열, 동률이면 입력 순서 (예: ["kim 20", "lee 18"] -> ["lee", "kim"])"""
    ordered = sorted(lines,key = lambda line: int(line.split()[1]))
    return [line.split()[0] for line in ordered]
        
