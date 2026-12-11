# Writes lab_devices.csv: typical power use for a made-up classroom lab.
# The watts are rough, typical values. Measure real ones with a plug-in power meter.
import csv
import os

folder = os.path.join(os.path.expanduser("~"), "ics3u", "module-06", "lesson-07")
os.makedirs(folder, exist_ok=True)
path = os.path.join(folder, "lab_devices.csv")

rows = [
    ["device", "watts", "count", "hours_per_day", "days_per_year"],
    ["Desktop computer", 95, 30, 6, 190],
    ["Monitor", 25, 30, 6, 190],
    ["Laptop", 45, 15, 4, 190],
    ["Projector", 250, 1, 5, 190],
    ["Network switch", 40, 2, 24, 365],
    ["Printer (idle)", 8, 2, 24, 365],
]
with open(path, "w", newline="") as file:
    csv.writer(file).writerows(rows)
print("Wrote", path)
