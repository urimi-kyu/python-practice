# Day 05 모범 답안 (다 풀고 나서 확인하세요)


def swap_ends(nums):
    result = nums.copy()
    if len(result) >= 2:
        result[0], result[-1] = result[-1], result[0]
    return result


def remove_duplicates(nums):
    result = []
    for n in nums:
        if n not in result:
            result.append(n)
    return result


def second_largest(nums):
    unique = remove_duplicates(nums)
    if len(unique) < 2:
        return None
    unique.remove(max(unique))
    return max(unique)


def longest_word(sentence):
    best = ""
    for word in sentence.split():
        if len(word) > len(best):
            best = word
    return best
