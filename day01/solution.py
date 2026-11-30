# Day 01 모범 답안 (다 풀고 나서 확인하세요)


def swap(a, b):
    return b, a


def format_profile(name, age, city):
    return f"이름: {name} / 나이: {age}세 / 도시: {city}"


def seconds_to_hms(seconds):
    hours = seconds // 3600
    minutes = seconds % 3600 // 60
    secs = seconds % 60
    return f"{hours}시간 {minutes}분 {secs}초"


def sum_of_line(line):
    return sum(map(int, line.split()))
