# 채점용 테스트 파일입니다. 이 파일은 고치지 마세요!
import pytest

from solution05 import is_balanced, last_card


# 1. is_balanced
@pytest.mark.parametrize(
    "s, expected",
    [
        ("()", True),
        ("(())", True),
        ("()()", True),
        ("(()", False),
        ("())", False),
        (")(", False),
        ("", True),
    ],
)
def test_01_is_balanced(s, expected):
    assert is_balanced(s) == expected


# 2. last_card
@pytest.mark.parametrize(
    "n, expected",
    [
        (1, 1),
        (2, 2),
        (3, 2),
        (4, 4),
        (6, 4),
        (7, 6),
        (10, 4),
    ],
)
def test_02_last_card(n, expected):
    assert last_card(n) == expected
