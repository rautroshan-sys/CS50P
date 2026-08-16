from seasons import check
from datetime import date
import pytest


def test_valid():
    assert check(2005, 5, 10) == date(2005, 5, 10)


def test_leapyear():
    assert check(2024, 2, 29) == date(2024, 2, 29)


def test_invalid():
    with pytest.raises(SystemExit):
        check(2005, 13, 10)


def test_invalidday():
    with pytest.raises(SystemExit):
        check(2005, 2, 30)