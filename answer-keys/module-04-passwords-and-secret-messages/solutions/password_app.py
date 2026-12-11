# password_app.py: uses my password toolkit (Module 4 Assignment)
# Name: Sample solution (teacher)
# Date: 2026-12-10
#
# Save this file next to password_tools.py.
# Never type a real password: make them up.

import password_tools as tools

print("=== Password Toolkit ===")
choice = ""
while choice != "3":
    print()
    print("1. Check a password")
    print("2. Make a passphrase")
    print("3. Quit")
    choice = input("Choose 1, 2, or 3: ").strip()
    if choice == "1":
        password = input("Make up a password to check: ")
        print("Score:", tools.score(password), "out of 6")
        print("Time to crack:", tools.describe_time(tools.crack_seconds(password)))
        if password.lower() in tools.COMMON:
            print("Tip: this is one of the most common passwords. Never use it.")
        if len(password) < 12:
            print("Tip: longer is stronger. Aim for 12 or more characters.")
        if not tools.has_digit(password):
            print("Tip: add a digit.")
        if not tools.has_symbol(password):
            print("Tip: add a symbol or a space.")
        if len(password) < 16:
            print("Tip: a passphrase of four random words is long and easy to remember.")
    elif choice == "2":
        phrase = tools.make_passphrase(4)
        print("Your passphrase:", phrase)
        print("Time to crack:", tools.describe_time(tools.crack_seconds(phrase)))
    elif choice != "3":
        print("Please type 1, 2, or 3.")
print("Goodbye!")
