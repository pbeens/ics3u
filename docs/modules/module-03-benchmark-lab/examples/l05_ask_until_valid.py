cores = 0
while cores <= 0:
    try:
        cores = int(input("How many cores? "))
        if cores <= 0:
            print("Cores must be more than 0.")
    except ValueError:
        print("Please type a whole number, like 8.")
print("Thanks:", cores, "cores")
