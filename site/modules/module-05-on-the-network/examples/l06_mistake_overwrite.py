for day in ["Mon", "Tue", "Wed"]:
    with open("log.txt", "w") as file:
        file.write(day + "\n")
print(open("log.txt").read())
