with open("log.txt", "w") as file:
    file.write("first run\n")
    file.write("second run\n")

with open("log.txt") as file:
    text = file.read()
print(text)
print(text.count("\n"), "lines")
