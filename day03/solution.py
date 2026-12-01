# Day 03 모범 답안 (다 풀고 나서 확인하세요)


def sum_to_n(n):
    total = 0
    for i in range(1, n + 1):
        total += i
    return total


def count_multiples(limit, k):
    count = 0
    for i in range(1, limit + 1):
        if i % k == 0:
            count += 1
    return count


def digit_sum(n):
    total = 0
    while n > 0:
        total += n % 10
        n //= 10
    return total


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
            result.append(str(i))
    return result
