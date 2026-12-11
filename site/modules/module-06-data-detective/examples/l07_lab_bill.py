# Runs on your own computer only. Run l07_make_lab_csv.py first.
import csv
import os

RATE = 0.12    # dollars per kWh: an example, look up the real rate
path = os.path.join(os.path.expanduser("~"), "ics3u", "module-06", "lesson-07", "lab_devices.csv")

devices = []
yearly_kwh = []
with open(path, newline="") as file:
    reader = csv.reader(file)
    for row in reader:
        if row[0] != "device":
            watts = float(row[1])
            count = int(row[2])
            hours = float(row[3])
            days = int(row[4])
            devices.append(row[0])
            yearly_kwh.append(watts * count * hours * days / 1000)

total = 0
for i in range(len(devices)):
    total += yearly_kwh[i]
    print(f"{devices[i]:<18}{yearly_kwh[i]:>9.0f} kWh  ${yearly_kwh[i] * RATE:>8.2f}")
print(f"{'Total':<18}{total:>9.0f} kWh  ${total * RATE:>8.2f}")
