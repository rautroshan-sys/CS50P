import re
import sys


def main():
    print(validate(input("IPv4 Address: ")))


def validate(ip):
    part = ip.split(".")
    if not re.search(r"^(\d+)\.(\d+)\.(\d+)\.(\d+)$", ip):
        return False

    for p in part:
        if (len(p) > 1 and p.startswith("0")) or not (0 <= int(p) <= 255):
            return False
    return True


if __name__ == "__main__":
    main()