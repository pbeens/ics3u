pings = [22, 35, 19, 40, 28]
total = 0
over = 0
for p in pings:
    total += p
    if p > 30:
        over += 1
print(total, total / len(pings), over)
