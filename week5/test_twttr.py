from twttr import shorten

def test_lower():
    assert shorten("twitter") == "twttr"

def test_upper():
    assert shorten("TWITTER") == "TWTTR"

def test_num():
    assert shorten("cs50") == "cs50"

def test_punctuation():
    assert shorten("hello, world!") == "hll, wrld!"