speeds = [50, 120, 85, 20]
best = speeds[0]
for s in speeds:
    if s > best:
        best = s
print(best, sum(speeds) / len(speeds))
