"""Satu test lolos + satu test gagal (PoC MGY3-06, own test repo)."""


def test_poc_pass():
    assert 1 + 1 == 2


def test_poc_fail():
    assert 1 + 1 == 3
