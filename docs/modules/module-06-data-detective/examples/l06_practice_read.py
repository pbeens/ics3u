import csv

with open("days.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["day", "ms"])
    writer.writerow(["Mon", 30.5])
    writer.writerow(["Tue", -1])
    writer.writerow(["Wed", 45.5])

good = []
with open("days.csv", newline="") as file:
    for row in csv.reader(file):
        if row[0] != "day" and float(row[1]) >= 0:
            good.append(float(row[1]))
print(good)
print(sum(good) / len(good))
