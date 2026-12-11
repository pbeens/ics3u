# Runs on your own computer only: it reads a log file from your computer.
# Run l06_make_sample_log.py first, or point LOG_FILE at your own network_log.csv.
import csv
import os

home = os.path.expanduser("~")
LOG_FILE = os.path.join(home, "ics3u", "module-06", "lesson-06", "sample_network_log.csv")
# Your own log from Module 5: os.path.join(home, "ics3u", "toolkit", "network_log.csv")

stamps = []
sites = []
times = []
with open(LOG_FILE, newline="") as file:
    reader = csv.reader(file)
    for row in reader:
        if row[0] != "time":                # skip the heading row, if there is one
            stamps.append(row[0])
            sites.append(row[1])
            times.append(float(row[2]))

failed = 0
hours = []
totals = []
counts = []
for i in range(len(times)):
    if times[i] < 0:
        failed += 1
    else:
        hour = stamps[i][11:13]
        if hour not in hours:
            hours.append(hour)
            totals.append(0)
            counts.append(0)
        where = hours.index(hour)
        totals[where] += times[i]
        counts[where] += 1

print(len(times), "rows,", failed, "failed")
averages = []
for i in range(len(hours)):
    averages.append(totals[i] / counts[i])

slowest = 0
fastest = 0
for i in range(len(hours)):
    if averages[i] > averages[slowest]:
        slowest = i
    if averages[i] < averages[fastest]:
        fastest = i

print("Average by hour (ms):")
for i in range(len(hours)):
    print(f"  {hours[i]}:00  {averages[i]:6.1f}")
print("Slowest hour:", hours[slowest] + ":00,", round(averages[slowest], 1), "ms")
print("Fastest hour:", hours[fastest] + ":00,", round(averages[fastest], 1), "ms")
