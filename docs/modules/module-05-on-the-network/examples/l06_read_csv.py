import csv

with open("speeds.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["day", "mbps"])
    writer.writerow(["Mon", 48.5])
    writer.writerow(["Tue", 102.0])
    writer.writerow(["Wed", 87.25])

speeds = []
with open("speeds.csv", newline="") as file:
    reader = csv.reader(file)
    next(reader)    # skip the heading row
    for row in reader:
        speeds.append(float(row[1]))
print(speeds, max(speeds))
