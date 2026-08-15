import re
import sys


def main():
    print(parse(input("HTML: ")))


def parse(s):
    if re.search(r"<iframe[^>]*>", s, re.IGNORECASE):
        match = re.search(r'src="https?://(?:www\.)?youtube\.com/embed/([^"]+)"', s, re.IGNORECASE)
        if match:
            return f"https://youtu.be/{match.group(1)}"
    return None


if __name__ == "__main__":
    main()