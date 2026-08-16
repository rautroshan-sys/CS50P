from datetime import date
import sys
import inflect

p = inflect.engine()


def main():
    try:
        Y, M, D = [int(x) for x in input("Date of Birth: ").split("-")]
    except ValueError:
        sys.exit("Invalid Date")

    dob = check(Y, M, D)
    minutes = calculate(dob)
    words = p.number_to_words(minutes, andword="")

    print(words.capitalize() + " minutes")


def check(Y, M, D):
    try:
        return date(Y, M, D)
    except ValueError:
        sys.exit("Invalid Date")


def calculate(dob):
    return (date.today() - dob).days * 24 * 60


if __name__ == "__main__":
    main()