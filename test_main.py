from main import soma, subtrai
import pytest


def test_soma():
    assert soma(1, 2) == 3
    assert soma(-1, 1) == 0
    assert soma(0, 0) == 0


def test_subtrai():
    assert subtrai(5, 3) == 2
    assert subtrai(0, 4) == -4
    assert subtrai(-1, -1) == 0

