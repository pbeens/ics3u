address = "192.168.1.24"
for part in address.split("."):
    number = int(part)
    print(f"{number:>3}  {number:08b}")
