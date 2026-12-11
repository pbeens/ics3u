minutes = [548, 223, 222, 271, 330, 237, 412]

total = 0
for m in minutes:
    total += m
print("Total:", total // 60, "hours")
print("Average:", total // len(minutes) // 60, "hours a day")
