x = input("Item: ").casefold()

calories = {
    "apple" : "130",
    "avocado" : "50",
    "sweet cherries" : "100",
    "kiwifruit" : "90",
    "pear" : "100"
}

if x in calories:
    print("Calories:", calories[x])

