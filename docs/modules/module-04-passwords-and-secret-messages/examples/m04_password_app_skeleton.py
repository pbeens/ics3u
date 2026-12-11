# password_app.py: uses my password toolkit (Module 4 Assignment)
# Name:
# Date:
#
# Save this file next to password_tools.py. Complete every TODO.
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
        # TODO: print the score out of 6, the time to crack it, and at
        # least two tips based on what the password is missing.
        print("Score:", tools.score(password), "out of 6")
    elif choice == "2":
        # TODO: make a four-word passphrase, print it, and print how long
        # it would take to crack.
        print("Not finished yet.")
    elif choice != "3":
        print("Please type 1, 2, or 3.")
print("Goodbye!")
