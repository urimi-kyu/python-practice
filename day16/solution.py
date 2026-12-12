# Day 16 모범 답안 (다 풀고 나서 확인하세요)


def validate_age(text):
    try:
        age = int(text)
    except ValueError:
        raise ValueError("숫자가 아니에요")
    if age < 0 or age > 150:
        raise ValueError("나이는 0~150 사이여야 해요")
    return age


def safe_int(text, default=0):
    try:
        return int(text)
    except ValueError:
        return default


def safe_divide(a, b):
    try:
        return a / b
    except (ZeroDivisionError, TypeError):
        return None


def age_message(text):
    try:
        age = validate_age(text)
    except ValueError as e:
        return f"오류: {e}"
    else:
        return f"{age}살"


def sum_valid(nested):
    total = 0
    for item in nested:
        if isinstance(item, list):
            total += sum_valid(item)
        elif isinstance(item, (int, float)):
            total += item
        else:
            try:
                total += int(item)
            except (ValueError, TypeError):
                pass
    return total
