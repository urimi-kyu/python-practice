# Day 07 모범 답안 (다 풀고 나서 확인하세요)


def fizzbuzz_list(n):
    result = []
    for i in range(1, n + 1):
        if i % 15 == 0:
            result.append("FizzBuzz")
        elif i % 3 == 0:
            result.append("Fizz")
        elif i % 5 == 0:
            result.append("Buzz")
        else:
            result.append(i)
    return result


def count_vowels(text):
    count = 0
    for ch in text.lower():
        if ch in "aeiou":
            count += 1
    return count


def unique_words(sentence):
    unique = []
    for w in sentence.lower().split():
        if w not in unique:
            unique.append(w)
    return sorted(unique)


def transpose(grid):
    if len(grid) == 0:
        return []
    result = []
    for c in range(len(grid[0])):
        new_row = []
        for row in grid:
            new_row.append(row[c])
        result.append(new_row)
    return result
