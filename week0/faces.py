def convert(text):
    text = text.replace(":)", "🙂")
    text = text.replace(":(", "🙁")
    return text

user_text = input("TEXT = ")
result = convert(user_text)
print(result)