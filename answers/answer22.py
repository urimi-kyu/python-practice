# 22세트 모범 답안 (다 풀고 나서 확인하세요)


def digit_sum(s):
    total = 0
    for ch in s:
        if ch.isdigit():
            total += int(ch)
    return total


def sort_files(files):
    return sorted(files, key=lambda f: (f.split(".")[1], f.split(".")[0]))
