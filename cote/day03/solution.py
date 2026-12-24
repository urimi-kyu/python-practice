# 코테 문법 Day 03 모범 답안


def parse_pairs(text):
    lines = text.split("\n")
    n = int(lines[0])
    pairs = []
    for i in range(1, n + 1):
        a, b = map(int, lines[i].split())
        pairs.append((a, b))
    return pairs


def format_rows(grid):
    return "\n".join(" ".join(map(str, row)) for row in grid)


def sorted_indices(nums):
    return sorted(range(len(nums)), key=lambda i: nums[i])


def top_names(lines, k):
    people = []
    for line in lines:
        parts = line.split()
        people.append((parts[0], sum(map(int, parts[1:]))))
    people.sort(key=lambda p: (-p[1], p[0]))
    return [name for name, _ in people[:k]]
