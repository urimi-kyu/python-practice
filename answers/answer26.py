# 26세트 모범 답안 (다 풀고 나서 확인하세요)
import re


def rank_players(records):
    rows = []
    for line in records:
        name, solved, penalty = line.split()
        rows.append((name, int(solved), int(penalty)))
    rows.sort(key=lambda r: (-r[1], r[2], r[0]))

    result = []
    rank = 0
    prev = None
    for i, (name, solved, penalty) in enumerate(rows):
        if (solved, penalty) != prev:
            rank = i + 1
            prev = (solved, penalty)
        result.append("%d %s" % (rank, name))
    return result


def natural_sort(files):
    def make_key(name):
        m = re.match(r"(\D+)(\d{1,5})", name)
        return (m.group(1).lower(), int(m.group(2)))

    return sorted(files, key=make_key)
