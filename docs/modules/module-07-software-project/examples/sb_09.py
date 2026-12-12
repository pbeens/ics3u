address = "192.168.1.25"
parts = address.split(".")
print(parts)
print(len(parts))
print(int(parts[3]) + 1)
print(parts[0] == "192")
