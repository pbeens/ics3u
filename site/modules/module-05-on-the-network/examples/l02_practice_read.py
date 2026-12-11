mask = "255.255.255.0".split(".")
ones = 0
for part in mask:
    ones += f"{int(part):08b}".count("1")
print(mask)
print(ones)
