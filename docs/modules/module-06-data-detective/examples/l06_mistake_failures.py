times = [24.0, -1, 30.0, 27.0]

total = 0
for time in times:
    total += time
average = total / len(times)
print("Average:", round(average, 1), "ms")
print("Slowest:", max(times), "ms")
