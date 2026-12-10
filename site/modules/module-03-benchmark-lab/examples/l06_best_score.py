times_ms = [312, 287, 345, 268, 301]
best = times_ms[0]
for t in times_ms:
    if t < best:
        best = t
print("Best:", best, "ms")
print("Average:", sum(times_ms) / len(times_ms), "ms")
