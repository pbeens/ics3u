# Runs on your own computer only. Makes a made-up week of log rows, in the
# same form as Module 5's network_log.csv, so everyone has data to analyze.
import csv
import datetime
import os
import random

folder = os.path.join(os.path.expanduser("~"), "ics3u", "module-06", "lesson-06")
os.makedirs(folder, exist_ok=True)
path = os.path.join(folder, "sample_network_log.csv")

rng = random.Random(6)    # the same seed always makes the same log
sites = ["example.com", "python.org", "wikipedia.org"]
first_day = datetime.date(2026, 11, 2)

with open(path, "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["time", "site", "ms"])
    for day in range(7):
        date = first_day + datetime.timedelta(days=day)
        for hour in [7, 12, 16, 19, 21, 23]:
            stamp = f"{date.strftime('%Y-%m-%d')} {hour:02d}:00"
            for site in sites:
                ms = rng.uniform(18, 35)
                if hour in (19, 21):
                    ms = ms * rng.uniform(2, 4)    # the evening slowdown
                if rng.random() < 0.03:
                    ms = -1                        # a failed test
                writer.writerow([stamp, site, round(ms, 1)])
print("Wrote", path)
