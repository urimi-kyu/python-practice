# Day 18 모범 답안 (다 풀고 나서 확인하세요)
import json
import math
import os
from datetime import date


def circle_area(r):
    return round(math.pi * r ** 2, 2)


def days_until(today, target):
    return (date.fromisoformat(target) - date.fromisoformat(today)).days


def file_extension(filename):
    return os.path.splitext(filename)[1][1:].lower()


def best_student(path):
    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        return None
    if not data:
        return None
    return max(data, key=data.get)
