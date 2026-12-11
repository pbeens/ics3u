import csv

with open("tiny_log.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["time", "site", "ms"])
    writer.writerow(["2026-11-02 07:00", "example.com", 24.1])
    writer.writerow(["2026-11-02 19:00", "example.com", 88.5])
    writer.writerow(["2026-11-02 19:00", "python.org", -1])
    writer.writerow(["2026-11-02 21:00", "python.org", 97.2])

stamps = []
sites = []
times = []
with open("tiny_log.csv", newline="") as file:
    reader = csv.reader(file)
    for row in reader:
        if row[0] != "time":
            stamps.append(row[0])
            sites.append(row[1])
            times.append(float(row[2]))
print(len(times), "rows")
print(times)
