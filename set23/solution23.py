# 23세트: 2문제
# 문제 설명은 problems.md 를 보세요.
# 각 함수의 `pass`를 지우고 코드를 작성하면 됩니다.


def sort_words(words):
    """1. 중복을 없애고, 길이가 짧은 순 → 같으면 사전순으로 정렬 (예: ["b", "a", "b"] -> ["a", "b"])"""
    result = list(set(words))
    return sorted(result, key = lambda X: (len(X),X))


def group_anagrams(words):
    """2. 글자를 재배열하면 같아지는 단어끼리 묶기 (그룹 안은 사전순, 그룹은 큰 것 먼저·같으면 첫 단어 사전순)
    (예: ["eat", "tea", "tan", "ate", "nat", "bat"] -> [["ate", "eat", "tea"], ["nat", "tan"], ["bat"]])"""
    result = {}
    for word in words:
        key = "".join(sorted(word))
        if key not in result:
            result[key] = []
        result[key].append(word)
    for key in result:
        result[key].sort()
    answer = []
    for key in result:
        answer.append(result[key])
    return sorted(answer,key = lambda X:(-len(X),X[0]))

