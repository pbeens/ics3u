with open("log.txt", "w") as file:
    file.write("Monday 31.5\n")
with open("log.txt", "a") as file:
    file.write("Tuesday 18.0\n")
with open("log.txt", "a") as file:
    file.write("Wednesday 44.25\n")

for line in open("log.txt"):
    print(line.strip().split())
