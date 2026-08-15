import bank

def test_hello():
    assert bank.value("hello") == 0
    assert bank.value("HELLO") == 0
    assert bank.value("hello there") == 0

def test_h():
    assert bank.value("hi") == 20
    assert bank.value("Hey") == 20
    assert bank.value("HOWDY") == 20

def test_other():
    assert bank.value("whats up") == 100
    assert bank.value("Good morning") == 100
    assert bank.value("123") == 100