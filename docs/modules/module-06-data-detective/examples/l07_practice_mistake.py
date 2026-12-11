watts = [20, 60, 250]
hours = [8, 5]

total = 0
for i in range(len(watts)):
    total += watts[i] * hours[i] / 1000
print(total, "kWh")
