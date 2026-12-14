# Day 17 연습 — 문제 설명은 README.md 를 보세요.
# 각 함수의 `pass`를 지우고 코드를 작성한 뒤, 이 파일을 실행하면 채점 결과가 나옵니다.
import os
import tempfile


def count_lines(path):
    """1. 파일의 줄 수 (빈 줄 포함)"""
    with open(path,"r",encoding = "utf-8") as f:
        k = len(f.readlines())
    return k

def append_lines(path, lines):
    """2. 파일 끝에 한 줄씩 덧붙이고, 파일 전체 줄 수 돌려주기"""
    with open(path,"a",encoding="utf-8") as f:
        for line in lines:
            f.write(line + "\n")
    return count_lines(path)


def word_frequency(path):
    """3. 파일 속 단어 빈도 딕셔너리 (소문자로 통일)"""
    result = {}
    with open(path,"r",encoding="utf-8") as f:
        k = f.read().lower().split()
    for word in k:
        result[word] = result.get(word,0) +1
    return result


def sum_numbers_file(path):
    """4. 한 줄에 숫자 하나씩인 파일의 합. 잘못된 줄은 건너뛰고, 파일이 없으면 None (Day 16 복습)"""
    total = 0
    try:
        with open(path,"r",encoding="utf-8") as f:
            for line in f:
                try:
                    total += int(line)
                except:
                    pass
    except:
        return None     
    return total  


# ---------------- 채점 (아래는 고치지 않아도 됩니다) ----------------
# 채점할 때 임시 폴더에 아래 파일들을 만들어 그 안에서 실행해요.
FILES = {
    "sample.txt": "사과\n바나나\n\n체리\n",
    "empty.txt": "",
    "one.txt": "하나",
    "log.txt": "시작\n",
    "log2.txt": "원래\n",
    "words.txt": "Apple banana apple\nBanana cherry\napple\n",
    "spaces.txt": "  a   a\n\n b",
    "nums1.txt": "10\nabc\n\n5\n-3\n",
    "nums2.txt": "1\n2\n3",
    "nums3.txt": " 4 \n4.5\n",
}

CASES = [
    (
        "1. count_lines",
        count_lines,
        [
            (("sample.txt",), 4),
            (("empty.txt",), 0),
            (("one.txt",), 1),
        ],
    ),
    (
        "2. append_lines",
        append_lines,
        [
            (("log.txt", ["a", "b"]), 3),
            (("new.txt", ["x"]), 1),
            (("log2.txt", []), 1),
        ],
    ),
    (
        "3. word_frequency",
        word_frequency,
        [
            (("words.txt",), {"apple": 3, "banana": 2, "cherry": 1}),
            (("empty.txt",), {}),
            (("spaces.txt",), {"a": 2, "b": 1}),
        ],
    ),
    (
        "4. sum_numbers_file",
        sum_numbers_file,
        [
            (("nums1.txt",), 12),
            (("nums2.txt",), 6),
            (("nums3.txt",), 4),
            (("empty.txt",), 0),
            (("없는파일.txt",), None),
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
