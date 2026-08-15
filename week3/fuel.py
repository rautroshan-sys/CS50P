while True:
    try:
        user_input = input("Fraction: ")

        part = user_input.split("/")

        a = int(part[0].strip())
        b = int(part[1].strip())

        if a>b:
            continue

        if a<0 or b<0:
            continue


        if b == 0:
            continue

        result = a/b

        if result <= 0.01:
            print("E")

        elif result >= 0.99:
            print("F")

        else:
            percentage = round(result * 100)
            print(f"{percentage}%")

        break

    except ValueError:
        pass
    except IndexError:
        pass


