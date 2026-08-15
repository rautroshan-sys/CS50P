x = input("Input: ")
y = ""
vowels = "aeiouAEIOU"

for char in x:
    if char not in vowels:
        y = y + char

print("Output:", y)