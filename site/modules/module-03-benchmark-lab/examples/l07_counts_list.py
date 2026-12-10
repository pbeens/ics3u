counts = [0, 0, 0]
picks = [2, 0, 2, 1, 2]
for p in picks:
    counts[p] += 1
print(counts)
print("Most picked:", counts.index(max(counts)))
