from validator_collection import validators, checkers, errors

User = input("What's your email address? ")
print("Valid" if checkers.is_email(User) == True else "Invalid")