# 채점용 테스트 파일입니다. 이 파일은 고치지 마세요!
import pytest

from solution26 import rank_players, natural_sort


# 1. rank_players
@pytest.mark.parametrize(
    "records, expected",
    [
        (["alice 3 100", "bob 3 90", "carol 2 50"], ["1 bob", "2 alice", "3 carol"]),
        (
            ["dan 2 30", "amy 2 30", "eve 2 30", "fay 3 99", "gus 1 0"],
            ["1 fay", "2 amy", "2 dan", "2 eve", "5 gus"],
        ),
        (["x 1 0", "y 2 999"], ["1 y", "2 x"]),
        (["b 0 0", "a 0 0"], ["1 a", "1 b"]),
        (["kim 0 0"], ["1 kim"]),
        (["z9 10 1000000", "a1 10 1000000", "m5 10 999999"], ["1 m5", "2 a1", "2 z9"]),
        ([], []),
    ],
)
def test_01_rank_players(records, expected):
    assert rank_players(records) == expected


def test_01_rank_players_large():
    # 100,000명. i번째 사람은 벌점이 i // 2 라서 둘씩 공동 순위예요. 이름은 i 순서대로 사전순이에요.
    n = 100000

    def name(i):
        return "p%06d" % i

    records = ["%s 5 %d" % (name(i), i // 2) for i in range(n)]
    records = [records[(i * 7919) % n] for i in range(n)]  # 7919와 100000은 서로소라서 모두 한 번씩 섞여 들어가요
    expected = ["%d %s" % ((i // 2) * 2 + 1, name(i)) for i in range(n)]
    assert rank_players(records) == expected


# 2. natural_sort
@pytest.mark.parametrize(
    "files, expected",
    [
        (
            ["img12.png", "img10.png", "img2.png", "img1.png"],
            ["img1.png", "img2.png", "img10.png", "img12.png"],
        ),
        (
            ["F-5 Freedom Fighter", "B-50 Superfortress", "A-10 Thunderbolt II", "F-14 Tomcat"],
            ["A-10 Thunderbolt II", "B-50 Superfortress", "F-5 Freedom Fighter", "F-14 Tomcat"],
        ),
        (
            ["IMG1.png", "img02.png", "Img2.GIF", "img1.jpg"],
            ["IMG1.png", "img1.jpg", "img02.png", "Img2.GIF"],
        ),
        (["img01.png", "IMG1.png", "img001.png"], ["img01.png", "IMG1.png", "img001.png"]),
        (["a1b2", "a1b1"], ["a1b2", "a1b1"]),
        (["a10b1", "a9b2"], ["a9b2", "a10b1"]),
        (["foo 1", "foo1"], ["foo1", "foo 1"]),
        (["x99999", "x00001y", "x12345"], ["x00001y", "x12345", "x99999"]),
        (["a1"], ["a1"]),
    ],
)
def test_02_natural_sort(files, expected):
    assert natural_sort(files) == expected


def test_02_natural_sort_large():
    # 번호가 큰 쪽부터 입력해요. 같은 번호끼리는 "Img번호.png"가 "img번호.PNG"보다 먼저 들어와요. (총 100,000개)
    files = []
    for k in range(49999, -1, -1):
        files.append("Img%d.png" % k)
        files.append("img%d.PNG" % k)
    expected = []
    for k in range(50000):
        expected.append("Img%d.png" % k)
        expected.append("img%d.PNG" % k)
    assert natural_sort(files) == expected
