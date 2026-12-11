used = [80, 443, 8000]
port = 8000
while port in used:
    port += 1
print("Free port:", port)
