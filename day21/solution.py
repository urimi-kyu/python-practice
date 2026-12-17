# Day 21 모범 답안 (다 풀고 나서 확인하세요)


def power(base, exp):
    if exp == 0:
        return 1
    return base * power(base, exp - 1)


def parse_scores(text):
    result = []
    for piece in text.split():
        try:
            result.append(int(piece))
        except ValueError:
            continue
    return result


def top_words(path, n):
    try:
        with open(path, "r", encoding="utf-8") as f:
            words = f.read().lower().split()
    except FileNotFoundError:
        return []
    counts = {}
    for w in words:
        counts[w] = counts.get(w, 0) + 1
    return sorted(counts.items(), key=lambda p: (-p[1], p[0]))[:n]


def rank_students(path):
    students = []
    try:
        with open(path, "r", encoding="utf-8") as f:
            for line in f:
                parts = line.strip().split(",")
                if len(parts) != 2:
                    continue
                try:
                    students.append((parts[0], int(parts[1])))
                except ValueError:
                    continue
    except FileNotFoundError:
        return []
    students.sort(key=lambda p: -p[1])
    return [f"{i}등 {name} {score}점" for i, (name, score) in enumerate(students, start=1)]
