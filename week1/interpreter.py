user_input = input("Expression: ")

parts = user_input.split()

num1 = float(parts[0])
operator = parts[1]
num2 = float(parts[2])

if operator == "+":
    result = num1 + num2
elif operator == "-":
    result = num1 - num2
elif operator == "*":
    result = num1 * num2
elif operator == "/":
    result = num1 / num2
else:
    print("valid operation or number!")

print(round(result, 1))