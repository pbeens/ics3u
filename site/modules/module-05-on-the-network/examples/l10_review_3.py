times = [40, 15, 25]
low = times[0]
total = 0
for t in times:
    total += t
    if t < low:
        low = t
print(low, total / len(times))
