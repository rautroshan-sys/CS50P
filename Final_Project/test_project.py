from project import load, correct, quiz


def test_load(tmp_path):
    file = tmp_path / "cards.txt"
    file.write_text("What is 2+2?|4\nCapital of France?|Paris\n")
    assert load(str(file)) == [("What is 2+2?", "4"), ("Capital of France?", "Paris")]


def test_load_skips_blank_lines(tmp_path):
    file = tmp_path / "cards.txt"
    file.write_text("What is 2+2?|4\n\n\nCapital of France?|Paris\n")
    assert len(load(str(file))) == 2


def test_correct():
    assert correct("4", "4") is True
    assert correct("Paris", "paris") is True
    assert correct("Paris", "  Paris  ") is True
    assert correct("4", "5") is False


def test_quiz_score(monkeypatch):
    cards = [("What is 2+2?", "4"), ("Capital of France?", "Paris")]
    answers = iter(["4", "wrong"])
    monkeypatch.setattr("builtins.input", lambda _: next(answers))
    score, missed = quiz(cards)
    assert score == 1
    assert missed == [("Capital of France?", "Paris")]