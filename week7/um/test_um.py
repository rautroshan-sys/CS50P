import pytest
from um import count

def test_caseSensitive():
    assert count("Um, thanks for the album.") == 1
    assert count("Um, hello, um,  world") == 2

def test_Substr():
    assert count("yummy") == 0
    assert count("album") == 0

def test_ValidInput():
    assert count("hello, um, world") == 1
    assert count("umm...") == 0

