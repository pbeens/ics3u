top = [90, 50, 20]
new = 60

spot = 0
while spot < len(top) and top[spot] > new:
    spot += 1
top.insert(spot, new)
top.pop()
print(spot, top)
