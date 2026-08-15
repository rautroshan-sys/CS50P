import sys
import os
from PIL import Image, ImageOps


def main():
    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")

    valid = [".jpg", ".jpeg", ".png"]

    input = os.path.splitext(sys.argv[1])[1].lower()
    output = os.path.splitext(sys.argv[2])[1].lower()

    if input not in valid or output not in valid:
        sys.exit("Invalid input")
    if input != output:
        sys.exit("Input and output have different extensions")

    try:
        user = Image.open(sys.argv[1])
        shirt = Image.open("shirt.png")
        user = ImageOps.fit(user, shirt.size)
        user.paste(shirt, shirt)
        user.save(sys.argv[2])

    except FileNotFoundError:
        sys.exit("Input does not exist")


if __name__ == "__main__":
    main()