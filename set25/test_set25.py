# 채점용 테스트 파일입니다. 이 파일은 고치지 마세요!
import pytest

from solution25 import vocab_order, smallest_palindrome


# 1. vocab_order
@pytest.mark.parametrize(
    "words, m, expected",
    [
        (["apple", "ant", "sand", "apple", "append", "sand", "sand"], 4, ["sand", "apple", "append"]),
        (["bb", "a", "ccc", "a", "bb", "ccc"], 1, ["ccc", "bb", "a"]),
        (["dog", "cat", "dog", "cat", "ant"], 3, ["cat", "dog", "ant"]),
        (["abc", "abc", "ab"], 3, ["abc"]),
        (["a", "b"], 2, []),
        (["zebra"] * 3, 5, ["zebra"]),
        ([], 1, []),
    ],
)
def test_01_vocab_order(words, m, expected):
    assert vocab_order(words, m) == expected


def test_01_vocab_order_large():
    # 서로 다른 단어 431개. j번째 단어는 (j + 1)번씩 나와요 (총 93,096개). 횟수가 모두 달라서 j가 큰 단어부터 나와야 해요.
    def name(j):
        return chr(97 + j // 676) + chr(97 + (j // 26) % 26) + chr(97 + j % 26)

    words = []
    for j in range(431):
        words += [name(j)] * (j + 1)
    n = len(words)
    words = [words[(i * 7919) % n] for i in range(n)]  # 7919와 93096은 서로소라서 모든 단어가 정확히 한 번씩 섞여 들어가요
    assert len(words) == 93096
    assert vocab_order(words, 3) == [name(j) for j in range(430, -1, -1)]


# 2. smallest_palindrome
IMPOSSIBLE = "I'M SORRY HANSOO"


@pytest.mark.parametrize(
    "text, expected",
    [
        ("AABB", "ABBA"),
        ("AAABB", "ABABA"),
        ("Race car!", "ACRERCA"),
        ("MADAM", "AMDMA"),
        ("112 a 3", "A"),
        ("Aa", "AA"),
        ("ABC", IMPOSSIBLE),
        ("AAABBB", IMPOSSIBLE),
    ],
)
def test_02_smallest_palindrome(text, expected):
    assert smallest_palindrome(text) == expected


def test_02_smallest_palindrome_large():
    # A 40,001개(홀수), B 30,000개, C 20,000개, D 9,998개 → 총 100,000글자 중 영어 글자는 99,999개 + 숫자·공백 1개 섞기
    letters = "A" * 40001 + "b" * 30000 + "C" * 20000 + "d" * 9998
    letters = letters[::2] + letters[1::2]
    text = letters[:50000] + " " + letters[50000:]
    half = "A" * 20000 + "B" * 15000 + "C" * 10000 + "D" * 4999
    assert smallest_palindrome(text) == half + "A" + half[::-1]
