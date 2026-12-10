# Rule: a password needs 12 or more characters.
password = input("Password? ")
if len(password) > 12:
    print("Long enough")
else:
    print("Too short")
