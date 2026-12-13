# Day 17 모범 답안 (다 풀고 나서 확인하세요)


def count_lines(path):
    with open(path, encoding="utf-8") as f:
        return len(f.readlines())


def append_lines(path, lines):
    with open(path, "a", encoding="utf-8") as f:
        for line in lines:
            f.write(line + "\n")
    return count_lines(path)


def word_frequency(path):
    with open(path, encoding="utf-8") as f:
        words = f.read().lower().split()
    counts = {}
    for w in words:
        counts[w] = counts.get(w, 0) + 1
    return counts


def sum_numbers_file(path):
    total = 0
    try:
        with open(path, encoding="utf-8") as f:
            for line in f:
                try:
                    total += int(line.strip())
                except ValueError:
                    pass
    except FileNotFoundError:
        return None
    return total
