# 19세트: 2문제
# 문제 설명은 problems.md 를 보세요.
# 각 함수의 `pass`를 지우고 코드를 작성하면 됩니다.


def is_anagram(a, b):
    """1. 글자의 종류와 개수가 같은지 (예: "listen", "silent" -> True)"""
    def sort_word(word):
        sorted_list = sorted(word)
        return sorted_list
    if sort_word(a) == sort_word(b):
        return True
    else:
        return False


def total_by_name(records):
    """2. (이름, 금액) 리스트에서 이름별 금액 합 딕셔너리 (예: [("kim", 100), ("kim", 30)] -> {"kim": 130})"""
    answer = {}
    for name,money in records:
        if name in answer:
            answer[name] += money
        else:
            answer[name] = money
    return answer
