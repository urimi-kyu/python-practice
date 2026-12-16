# 16세트 모범 답안 (다 풀고 나서 확인하세요)


def min_coins(amount):
    count = 0
    for coin in [500, 100, 50, 10]:
        count += amount // coin
        amount = amount % coin
    return count


def ox_score(result):
    streak = 0
    total = 0
    for c in result:
        if c == 'O':
            streak += 1
            total += streak
        else:
            streak = 0
    return total
