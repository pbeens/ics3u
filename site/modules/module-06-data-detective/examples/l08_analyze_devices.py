# Runs on your own computer only. Run l08_make_devices_csv.py first.
import csv
import os

THIS_YEAR = 2026
path = os.path.join(os.path.expanduser("~"), "ics3u", "module-06", "lesson-08", "school_devices.csv")

devices = []
years = []
conditions = []
with open(path, newline="") as file:
    reader = csv.reader(file)
    for row in reader:
        if row[0] != "device":
            devices.append(row[0])
            years.append(int(row[1]))
            conditions.append(row[2])

kinds = []
counts = []
for condition in conditions:
    if condition not in kinds:
        kinds.append(condition)
        counts.append(0)
    counts[kinds.index(condition)] += 1

print(len(devices), "devices")
for i in range(len(kinds)):
    print(f"  {kinds[i]:<11}{counts[i]:>3}  {counts[i] / len(devices) * 100:.0f}%")

total_age = 0
oldest = 0
reuse = 0
for i in range(len(years)):
    age = THIS_YEAR - years[i]
    total_age += age
    if age > THIS_YEAR - years[oldest]:
        oldest = i
    if conditions[i] == "works" and age <= 8:
        reuse += 1
print("Average age:", round(total_age / len(years), 1), "years")
print("Oldest:", devices[oldest], THIS_YEAR - years[oldest], "years")
print("Working and 8 years old or less (could be passed on):", reuse)
