top = [1583269, 855922, 452161, 381996, 348706]
gone = 2                                   # remove 452161

for i in range(gone, len(top) - 1):        # shift everything after it left
    top[i] = top[i + 1]
top.pop()                                  # the last slot is now a spare copy
print(top)

other = [1583269, 855922, 452161, 381996, 348706]
del other[2]
print(other)
