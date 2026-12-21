# 채점용 테스트 파일입니다. 이 파일은 고치지 마세요!
import pytest

from solution21 import sort_desc, youngest_first


# 1. sort_desc
@pytest.mark.parametrize(
    "line, expected",
    [
        ("3 10 2", "10 3 2"),
        ("9 10 100", "100 10 9"),
        ("-1 -10 0", "0 -1 -10"),
        ("1 1 2", "2 1 1"),
        ("5", "5"),
        ("", ""),
    ],
)
def test_01_sort_desc(line, expected):
    assert sort_desc(line) == expected


# 2. youngest_first
@pytest.mark.parametrize(
    "lines, expected",
    [
        (["kim 20", "lee 18", "park 20"], ["lee", "kim", "park"]),
        (["b 10", "a 9", "c 10", "d 9"], ["a", "d", "b", "c"]),
        (["z 100", "y 25"], ["y", "z"]),
        (["c 5", "b 5", "a 5"], ["c", "b", "a"]),
        (["x 7"], ["x"]),
        ([], []),
    ],
)
def test_02_youngest_first(lines, expected):
    assert youngest_first(lines) == expected
