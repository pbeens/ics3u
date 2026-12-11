address = "192.168.1.24"
parts = address.split(".")
print(parts)
print(len(parts), parts[0])
print(parts[0] + parts[1])
print(int(parts[0]) + int(parts[1]))
