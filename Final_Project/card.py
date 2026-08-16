import sys


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "flashcards.txt"
    cards = load(path)
    print(f"\nScore: {quiz(cards)}/{len(cards)}")


def load(path):
    with open(path, encoding="utf-8") as f:
        return [tuple(p.strip() for p in line.split("|")) for line in f if line.strip()]


def correct(expected, given):
    return given.strip().lower() == expected.strip().lower()


def quiz(cards):
    score = 0
    for question, answer in cards:
        if correct(answer, input(f"{question} ")):
            print("Correct!")
            score += 1
        else:
            print(f"Wrong. The answer was: {answer}")
    return score


if __name__ == "__main__":
    main()