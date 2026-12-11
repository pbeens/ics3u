with open("pings.txt", "w") as file:
    for ms in [20, 35, 25]:
        file.write(str(ms) + "\n")

total = 0
for line in open("pings.txt"):
    total += int(line)
print(total)
