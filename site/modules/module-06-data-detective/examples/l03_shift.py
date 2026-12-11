top = [1583269, 855922, 452161, 348706]    # biggest first
new = 381996

top.append(0)                              # make room at the end
spot = 0
while spot < len(top) - 1 and top[spot] > new:
    spot += 1
for i in range(len(top) - 1, spot, -1):    # shift everything after the spot right
    top[i] = top[i - 1]
top[spot] = new
print(top)
