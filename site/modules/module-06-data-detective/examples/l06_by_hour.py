# Eight rows from a made-up log.
stamps = ["2026-11-02 07:00", "2026-11-02 19:00", "2026-11-02 21:00", "2026-11-03 07:00",
          "2026-11-03 19:00", "2026-11-03 19:00", "2026-11-03 21:00", "2026-11-04 07:00"]
times = [24.1, 88.5, 97.2, 21.0, -1, 91.3, 102.4, 26.5]

hours = []
totals = []
counts = []
for i in range(len(times)):
    if times[i] >= 0:
        hour = stamps[i][11:13]
        if hour not in hours:
            hours.append(hour)
            totals.append(0)
            counts.append(0)
        where = hours.index(hour)
        totals[where] += times[i]
        counts[where] += 1

slowest = 0
for i in range(len(hours)):
    average = totals[i] / counts[i]
    print(hours[i], round(average, 1))
    if average > totals[slowest] / counts[slowest]:
        slowest = i
print("Slowest hour:", hours[slowest])
