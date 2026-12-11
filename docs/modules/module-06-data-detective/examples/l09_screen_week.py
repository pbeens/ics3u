# One week of screen time (minutes) from sample-folder/data/screen-time-alex.csv.
days = ["2026-08-03", "2026-08-04", "2026-08-05", "2026-08-06", "2026-08-07", "2026-08-08", "2026-08-09"]
school = [234, 45, 101, 65, 207, 147, 207]
gaming = [168, 170, 76, 68, 91, 43, 13]
video = [146, 8, 45, 138, 32, 47, 192]
GOAL = 240    # a personal goal: at most 4 hours (240 minutes) of gaming and video a day

busiest = 0
busiest_total = 0    # no day can have fewer than 0 minutes
over = 0
for i in range(len(days)):
    leisure = gaming[i] + video[i]
    day_total = school[i] + leisure
    if leisure > GOAL:
        over += 1
    if day_total > busiest_total:
        busiest_total = day_total
        busiest = i
print("Busiest day:", days[busiest], busiest_total, "minutes")
print("Days over the goal:", over)
