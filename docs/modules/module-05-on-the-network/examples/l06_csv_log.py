import csv

rows = [["2026-12-14 09:05", "example.com", 31.5],
        ["2026-12-14 09:05", "python.org", 18.0]]
with open("network_log.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["time", "site", "ms"])
    for row in rows:
        writer.writerow(row)

print(open("network_log.csv").read())
