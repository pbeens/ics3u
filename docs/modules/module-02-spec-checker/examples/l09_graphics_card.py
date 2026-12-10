answer = input("Does this computer have a graphics card? ")
answer = answer.strip().lower()
if answer == "yes" or answer == "y":
    print("Graphics card: PASS")
elif answer == "no" or answer == "n":
    print("Graphics card: FAIL")
else:
    print("Please answer yes or no.")
