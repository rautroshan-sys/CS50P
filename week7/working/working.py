import re
import sys


def main():
    try:
        print(convert(input("Hours: ")))
    except ValueError:
        sys.exit("ValueError")


def convert(s):
    pattern = r"^(\d{1,2})(?::([0-5]\d))?\s+(AM|PM)\s+to\s+(\d{1,2})(?::([0-5]\d))?\s+(AM|PM)$"
    match = re.search(pattern, s.strip(), re.IGNORECASE)

    if not match:
        raise ValueError

    h1 = int(match.group(1))
    m1 = match.group(2) or "00"
    p1 = match.group(3).upper()

    h2 = int(match.group(4))
    m2 = match.group(5) or "00"
    p2 = match.group(6).upper()

    if not (1 <= h1 <= 12) or not (1 <= h2 <= 12):
        raise ValueError

    h1 = (h1 % 12) + (12 if p1 == "PM" else 0)
    h2 = (h2 % 12) + (12 if p2 == "PM" else 0)

    return f"{h1:02}:{m1} to {h2:02}:{m2}"


if __name__ == "__main__":
    main()