# Day 18 연습 — 문제 설명은 README.md 를 보세요.
# 각 함수의 `pass`를 지우고 코드를 작성한 뒤, 이 파일을 실행하면 채점 결과가 나옵니다.
# 필요한 import (math, datetime, os, json 등)는 아래에 직접 추가하세요.
import os
import tempfile
from math import pi
from datetime import date
import json 

def circle_area(r):
    """1. 반지름 r 인 원의 넓이 (소수 둘째 자리까지 반올림)"""
    return round(pi * (r ** 2) ,2)


def days_until(today, target):
    """2. "YYYY-MM-DD" 두 날짜 사이의 일 수 (target - today)"""
    d_today = date.fromisoformat(today)
    d_target = date.fromisoformat(target)
    return (d_target - d_today).days


def file_extension(filename):
    """3. 파일 이름의 확장자 (점 없이, 소문자. 없으면 "")"""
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


# ---------------- 채점 (아래는 고치지 않아도 됩니다) ----------------
# 채점할 때 임시 폴더에 아래 파일들을 만들어 그 안에서 실행해요.
FILES = {
    "scores.json": '{"철수": 80, "영희": 95, "민수": 70}',
    "one.json": '{"하나": 50}',
    "empty.json": "{}",
}

CASES = [
    (
        "1. circle_area",
        circle_area,
        [
            ((1,), 3.14),
            ((2,), 12.57),
            ((10,), 314.16),
            ((0,), 0.0),
        ],
    ),
    (
        "2. days_until",
        days_until,
        [
            (("2026-12-15", "2026-12-25"), 10),
            (("2026-12-15", "2026-12-15"), 0),
            (("2026-12-25", "2026-12-15"), -10),
            (("2026-12-30", "2027-01-02"), 3),
            (("2028-02-28", "2028-03-01"), 2),
        ],
    ),
    (
        "3. file_extension",
        file_extension,
        [
            (("report.pdf",), "pdf"),
            (("PHOTO.JPG",), "jpg"),
            (("archive.tar.gz",), "gz"),
            (("README",), ""),
        ],
    ),
    (
        "4. best_student",
        best_student,
        [
            (("scores.json",), "영희"),
            (("one.json",), "하나"),
            (("empty.json",), None),
            (("없는파일.json",), None),
        ],
    ),
]


def run():
    passed_all = 0
    old_dir = os.getcwd()
    with tempfile.TemporaryDirectory() as tmp:
        for name, text in FILES.items():
            with open(os.path.join(tmp, name), "w", encoding="utf-8") as f:
                f.write(text)
        os.chdir(tmp)
        try:
            for title, func, cases in CASES:
                failures = []
                for args, expected in cases:
                    try:
                        got = func(*args)
                    except Exception as error:  # 오류가 나도 다음 문제를 계속 채점
                        got = f"오류: {error!r}"
                    if got != expected:
                        failures.append((args, expected, got))
                if failures:
                    print(f"❌ {title}")
                    for args, expected, got in failures:
                        print(f"    입력 {args} → 기대 {expected!r}, 결과 {got!r}")
                else:
                    print(f"✅ {title}")
                    passed_all += 1
        finally:
            os.chdir(old_dir)
    print(f"\n{passed_all}/{len(CASES)} 문제 통과")


if __name__ == "__main__":
    run()
