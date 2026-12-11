# Runs on your own computer only: it needs your sample folder.
import csv
import os

path = os.path.join(os.path.expanduser("~"), "ics3u", "sample-folder", "data", "screen-time-sam.csv")
GOAL = 240    # a personal goal: at most 4 hours (240 minutes) of gaming and video a day

days = []
school = []
gaming = []
video = []
with open(path, newline="") as file:
    reader = csv.reader(file)
    for row in reader:
        if row[0] != "date":
            days.append(row[0])
            school.append(int(row[1]))
            gaming.append(int(row[2]))
            video.append(int(row[3]))

busiest = 0
busiest_total = 0    # no day can have fewer than 0 minutes
over = 0
total = 0
for i in range(len(days)):
    leisure = gaming[i] + video[i]
    day_total = school[i] + leisure
    total += day_total
    if leisure > GOAL:
        over += 1
    if day_total > busiest_total:
        busiest_total = day_total
        busiest = i

print(len(days), "days, from", days[0], "to", days[-1])
print("Average:", round(total / len(days) / 60, 1), "hours a day")
print("Busiest day:", days[busiest], round(busiest_total / 60, 1), "hours")
print("Days with gaming and video over", GOAL // 60, "hours:", over)
