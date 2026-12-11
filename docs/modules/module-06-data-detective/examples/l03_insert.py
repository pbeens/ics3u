top = [1583269, 855922, 452161, 348706]    # biggest first
new = 381996

spot = 0
while spot < len(top) and top[spot] > new:
    spot += 1
top.insert(spot, new)
print("Inserted at index", spot)
print(top)
