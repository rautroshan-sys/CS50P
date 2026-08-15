import sys


def main():
    if len(sys.argv) != 2:
        sys.exit("Missing command-line argument")

    try:
        n = float(sys.argv[1])
    except ValueError:
        sys.exit("Command-line argument is not a number")

    usd = 97845.0243

    cost = n * usd
    print(f"${cost:,.4f}")


if __name__ == "__main__":
    main()