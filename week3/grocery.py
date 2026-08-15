d = {}

while True:
    try:
        i = input().strip().upper()

        if i in d:
            d[i] += 1
        else:
            d[i] = 1

    except EOFError:
        print()

        for k in sorted(d):
            print(f"{d[k]} {k}")
        break