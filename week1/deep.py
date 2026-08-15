print("What is the Answer to the Great Question of Life, the Universe, and Everything?")
text = input("").strip().casefold()
match text:
    case "42" | "Forty Two" | "forty two" | "forty-two":
        print("Yes")
    case _:
        print("No")
