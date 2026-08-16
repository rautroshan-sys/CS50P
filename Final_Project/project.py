import random
import sys


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "flashcards.txt"
    cards = load(path)
    random.shuffle(cards)
    score, missed = quiz(cards)
    print(f"\nScore: {score}/{len(cards)}")
    if missed:
        print("Missed:")
        for question, answer in missed:
            print(f"  {question} -> {answer}")


def load(path):
    with open(path, encoding="utf-8") as f:
        return [tuple(p.strip() for p in line.split("|")) for line in f if line.strip()]


def correct(expected, given):
    return given.strip().lower() == expected.strip().lower()


def quiz(cards):
    score, missed = 0, []
    for question, answer in cards:
        if correct(answer, input(f"{question} ")):
            print("Correct!")
            score += 1
        else:
            print(f"Wrong. The answer was: {answer}")
            missed.append((question, answer))
    return score, missed


if __name__ == "__main__":
    main()