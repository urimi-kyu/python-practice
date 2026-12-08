# Day 12 모범 답안 (다 풀고 나서 확인하세요)


def total_score(students):
    return sum(s["score"] for s in students)


def passed_names(students, cut):
    return [s["name"] for s in students if s["score"] >= cut]


def group_by_city(people):
    result = {}
    for p in people:
        result.setdefault(p["city"], []).append(p["name"])
    return result


def deep_get(data, keys, default=None):
    current = data
    for key in keys:
        if isinstance(current, dict) and key in current:
            current = current[key]
        else:
            return default
    return current
