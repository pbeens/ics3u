import uuid

mac = uuid.getnode()
print("As a number:", mac)
print("In hex:     ", f"{mac:012x}")
print("In binary:  ", f"{mac:048b}")
print("Bits needed:", len(f"{mac:b}"))
