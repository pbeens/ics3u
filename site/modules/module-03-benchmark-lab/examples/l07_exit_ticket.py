counts = [0, 0, 0]
for roll in [1, 2, 2, 0, 2]:
    counts[roll] += 1
for i in range(3):
    print(i, "#" * counts[i])
