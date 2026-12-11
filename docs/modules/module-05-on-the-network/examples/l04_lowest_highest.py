times = [31.5, 18.0, 44.25, 26.25]
lowest = times[0]
highest = times[0]
for t in times:
    if t < lowest:
        lowest = t
    if t > highest:
        highest = t
print("Fastest:", lowest, "Slowest:", highest)
