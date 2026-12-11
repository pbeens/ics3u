# Writes school_devices.csv: a MADE-UP list of a school's devices, for practice.
# The numbers are invented. Replace them with your school's real list if you can get one.
import csv
import os
import random

folder = os.path.join(os.path.expanduser("~"), "ics3u", "module-06", "lesson-08")
os.makedirs(folder, exist_ok=True)
path = os.path.join(folder, "school_devices.csv")

rng = random.Random(8)
kinds = ["Desktop", "Laptop", "Monitor", "Projector", "Printer"]

with open(path, "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["device", "year", "condition"])
    for _ in range(40):
        kind = rng.choice(kinds)
        year = rng.randint(2012, 2025)
        age = 2026 - year
        chance = rng.random() + age / 30      # older devices are likelier to be broken
        if chance < 0.6:
            condition = "works"
        elif chance < 0.95:
            condition = "repairable"
        else:
            condition = "broken"
        writer.writerow([kind, year, condition])
print("Wrote", path)
