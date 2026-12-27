# 채점용 테스트 파일입니다. 이 파일은 고치지 마세요!
import pytest

from solution27 import statistics, top_players


# 1. statistics
@pytest.mark.parametrize(
    "nums, expected",
    [
        ([1, 3, 8, -2, 2], [2, 2, 1, 10]),
        ([5, 5, 5], [5, 5, 5, 0]),
        ([-1, -2, -2], [-2, -2, -2, 1]),
        ([4, 4, 7, 7, 1], [5, 4, 7, 6]),
        ([0], [0, 0, 0, 0]),
        ([-4000, 4000, 4000, -4000, 3], [1, 3, 4000, 8000]),
        ([2, 2, 3, 3, 3, 5, 5, 5, 9], [4, 3, 5, 7]),
    ],
)
def test_01_statistics(nums, expected):
    assert statistics(nums) == expected


def test_01_statistics_large():
    # 499,999개. -4000이 100,000개, 0이 200,001개, 4000이 199,998개예요. 순서는 섞여 있어요.
    base = [-4000] * 100000 + [0] * 200001 + [4000] * 199998
    n = len(base)  # 499,999 (7919와 서로소라서 아래처럼 섞어도 모두 한 번씩 들어가요)
    nums = [base[(i * 7919) % n] for i in range(n)]
    # 합 = -400,000,000 + 799,992,000 = 399,992,000 이고 ÷ 499,999 ≈ 799.99 → 800
    # 정렬하면 -4000이 0~99,999번째, 0이 100,000~300,000번째라서 가운데(249,999번째)는 0
    assert statistics(nums) == [800, 0, 0, 8000]


# 2. top_players
@pytest.mark.parametrize(
    "records, m, k, expected",
    [
        (["amy 50", "bob 70", "amy 80", "cat 80", "bob 20"], 2, 5, ["amy:80", "bob:70"]),
        (["amy 50", "bob 70", "amy 80", "cat 80", "bob 20"], 1, 2, ["cat:80", "amy:80"]),
        (["zed 5", "zed 9", "zed 1"], 3, 10, ["zed:9"]),
        (["a 1", "b 1"], 1, 1, ["b:1"]),
        (["a 1"], 2, 3, []),
        ([], 1, 1, []),
        (["x 0", "y 0", "x 0"], 1, 5, ["y:0", "x:0"]),
        (["ab 7", "b 7", "aa 7", "ab 3"], 1, 3, ["b:7", "ab:7", "aa:7"]),
    ],
)
def test_02_top_players(records, m, k, expected):
    assert top_players(records, m, k) == expected


def test_02_top_players_large():
    # 100,000개 기록, 사람 1,000명(u000 ~ u999). i번째 기록은 u(i % 1000)이고 점수는 i // 1000 이에요.
    # 사람마다 100번 기록하고 최고 점수는 모두 99예요. 그래서 이름이 사전순으로 뒤인 사람부터 나와요.
    records = ["u%03d %d" % (i % 1000, i // 1000) for i in range(100000)]
    expected = ["u%03d:99" % j for j in range(999, 989, -1)]
    assert top_players(records, 100, 10) == expected
    assert top_players(records, 101, 10) == []
