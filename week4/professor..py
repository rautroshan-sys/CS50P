import random


def main():
    lvl = get_level()
    score = 0

    for _ in range(10):
        x = generate_integer(lvl)
        y = generate_integer(lvl)
        ans = x + y
        tries = 0

        while tries < 3:
            try:
                guess = int(input(f"{x} + {y} = "))
                if guess == ans:
                    score += 1
                    break
                else:
                    print("EEE")
                    tries += 1
            except ValueError:
                print("EEE")
                tries += 1

        if tries == 3:
            print(f"{x} + {y} = {ans}")

    print(f"Score: {score}")


def get_level():
    while True:
        try:
            lvl = int(input("Level: "))
            if lvl in [1,2,3]:
                return lvl
        except ValueError:
            pass


def generate_integer(lvl):
    if lvl not in [1,2,3]:
        raise ValueError("Level must be 1, 2, or 3")
    if lvl == 1:
        return random.randint(0, 9)
    elif lvl == 2:
        return random.randint(10, 99)
    else:
        return random.randint(100, 999)


if __name__ == "__main__":
    main()