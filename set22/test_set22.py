# 채점용 테스트 파일입니다. 이 파일은 고치지 마세요!
import pytest

from solution22 import digit_sum, sort_files


# 1. digit_sum
@pytest.mark.parametrize(
    "s, expected",
    [
        ("a1b2c3", 6),
        ("abc", 0),
        ("", 0),
        ("12", 3),
        ("x9y9", 18),
        ("a10b", 1),
        ("0", 0),
    ],
)
def test_01_digit_sum(s, expected):
    assert digit_sum(s) == expected


# 2. sort_files
@pytest.mark.parametrize(
    "files, expected",
    [
        (["b.txt", "a.txt", "c.py"], ["c.py", "a.txt", "b.txt"]),
        (["a.py", "a.c", "a.txt"], ["a.c", "a.py", "a.txt"]),
        (["b.py", "a.txt", "a.py", "b.c"], ["b.c", "a.py", "b.py", "a.txt"]),
        (["file2.txt", "file10.txt"], ["file10.txt", "file2.txt"]),
        (["ab.md", "a.md"], ["a.md", "ab.md"]),
        (["x.py"], ["x.py"]),
        ([], []),
    ],
)
def test_02_sort_files(files, expected):
    assert sort_files(files) == expected
