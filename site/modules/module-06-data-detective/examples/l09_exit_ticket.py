minutes = [90, 150, 60]

total = 0
for m in minutes:
    total += m
print(total // 60, total % 60)
print(round(total / len(minutes), 1))
