LIMIT = 30
times = [31.5, 18.0, 44.25, 26.25]
slow = 0
for t in times:
    if t > LIMIT:
        slow += 1
print(slow, "of", len(times), "over", LIMIT, "ms")
