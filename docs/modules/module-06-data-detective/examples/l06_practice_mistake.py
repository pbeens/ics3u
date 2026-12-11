import csv

with open("days.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["day", "ms"])
    writer.writerow(["Mon", 30.5])
    writer.writerow(["Tue", 45.5])

times = []
with open("days.csv", newline="") as file:
    for row in csv.reader(file):
        times.append(float(row[1]))
print(times)
