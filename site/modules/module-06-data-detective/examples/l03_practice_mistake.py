top = [300, 200, 100]
new = 50

spot = 0
while top[spot] > new:
    spot += 1
top.insert(spot, new)
print(top)
