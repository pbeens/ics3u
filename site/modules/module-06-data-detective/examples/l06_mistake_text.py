import csv

with open("tiny_log.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["time", "site", "ms"])
    writer.writerow(["2026-11-02 07:00", "example.com", 24.1])
    writer.writerow(["2026-11-02 19:00", "example.com", 88.5])

total = 0
with open("tiny_log.csv", newline="") as file:
    reader = csv.reader(file)
    for row in reader:
        total += row[2]
print("Total:", total)
