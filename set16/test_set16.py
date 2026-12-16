# 채점용 테스트 파일입니다. 이 파일은 고치지 마세요!
import pytest

from solution16 import min_coins, ox_score


# 1. min_coins
@pytest.mark.parametrize(
    "amount, expected",
    [
        (1260, 6),
        (490, 9),
        (500, 1),
        (60, 2),
        (10, 1),
        (0, 0),
        (990, 10),
    ],
)
def test_01_min_coins(amount, expected):
    assert min_coins(amount) == expected


# 2. ox_score
@pytest.mark.parametrize(
    "result, expected",
    [
        ("OOXOOOXO", 10),
        ("OOOO", 10),
        ("XXX", 0),
        ("OXOXOX", 3),
        ("OOOXOOO", 12),
        ("O", 1),
        ("", 0),
    ],
)
def test_02_ox_score(result, expected):
    assert ox_score(result) == expected
