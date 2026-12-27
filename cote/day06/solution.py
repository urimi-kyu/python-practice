# 코테 문법 Day 06 모범 답안


def top_k(nums, k):
    return sorted(nums, reverse=True)[:k]


def sort_players(players):
    result = sorted(players, key=lambda p: p[0], reverse=True)  # 1) 보조 기준: 이름 역순
    result.sort(key=lambda p: -p[1])                            # 2) 주 기준: 점수 내림차순
    return result


def competition_rank(scores):
    rank_of = {}
    for i, score in enumerate(sorted(scores, reverse=True), 1):
        if score not in rank_of:  # 처음 나온 점수의 자리가 그 점수의 등수
            rank_of[score] = i
    return [rank_of[score] for score in scores]


def word_list(text):
    words = set()
    for w in text.split():
        if all("a" <= ch <= "z" for ch in w):
            words.add(w)
    return sorted(words, key=lambda w: (-len(w), w))
