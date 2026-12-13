# 채점용 테스트 파일입니다. 이 파일은 고치지 마세요!
import pytest

from solution13 import remove_pairs, queue_ops


# 1. remove_pairs
@pytest.mark.parametrize(
    "s, expected",
    [
        ("abba", ""),
        ("abc", "abc"),
        ("aabbc", "c"),
        ("abccba", ""),
        ("aaa", "a"),
        ("", ""),
        ("abab", "abab"),
    ],
)
def test_01_remove_pairs(s, expected):
    assert remove_pairs(s) == expected


# 2. queue_ops
@pytest.mark.parametrize(
    "commands, expected",
    [
        (["push 1", "push 2", "pop", "pop", "pop"], [1, 2, -1]),
        (["pop"], [-1]),
        (["push 5", "push -3", "pop", "push 7", "pop", "pop"], [5, -3, 7]),
        (["push 9"], []),
        ([], []),
        (["push 0", "pop", "pop"], [0, -1]),
    ],
)
def test_02_queue_ops(commands, expected):
    assert queue_ops(commands) == expected
