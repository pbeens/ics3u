speeds = [50.0, 120.0, 85.0]
highest = speeds[0]
for i in range(len(speeds)):
    if speeds > highest:
        highest = speeds[i]
print(highest)
