stamps = ["2026-11-02 19:00", "2026-11-02 07:00", "2026-11-03 19:00"]
times = [90.0, 20.0, -1]

total = 0
count = 0
for i in range(len(times)):
    if stamps[i][11:13] == "19" and times[i] >= 0:
        total += times[i]
        count += 1
print(count, total / count)
