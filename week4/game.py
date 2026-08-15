import random

def main():
    while True:
        try:
            n = int(input("Level: "))
            if n > 0:
                break
        except ValueError:
            pass

    value = random.randint(1, n)

    while True:
        try:
            guess = int(input("Guess: "))
            if guess <= 0:
                continue
            if guess < value:
                print("Too small!")
            elif guess > value:
                print("Too large!")
            else:
                print("Just right!")
                break
        except ValueError:
            pass 

if __name__ == "__main__":
    main()