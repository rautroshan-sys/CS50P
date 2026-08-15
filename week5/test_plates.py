from plates import is_valid

def test_length():
    assert is_valid("AA") is True
    assert is_valid("ABCDEF") is True
    assert is_valid("A") is False
    assert is_valid("AAAAAAA") is False

def test_start_letters():
    assert is_valid("AA") is True
    assert is_valid("A1") is False
    assert is_valid("12") is False
    assert is_valid("1A") is False

def test_number_placement():
    assert is_valid("AAA222") is True
    assert is_valid("AAA22A") is False
    assert is_valid("AA2A22") is False
    assert is_valid("A12345") is False

def test_zero_placement():
    assert is_valid("CS50") is True
    assert is_valid("CS05") is False
    assert is_valid("AAA0") is False

def test_punctuation():
    assert is_valid("AA.") is False
    assert is_valid("AA ") is False
    assert is_valid("AA!") is False