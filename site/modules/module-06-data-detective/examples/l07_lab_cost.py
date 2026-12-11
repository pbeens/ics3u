RATE = 0.12    # dollars per kWh: an example, look up the real rate

devices = ["Desktop computer", "Monitor", "Projector", "Network switch"]
watts = [95, 25, 250, 40]
counts = [30, 30, 1, 2]
hours = [6, 6, 5, 24]
days = [190, 190, 190, 365]

total_kwh = 0
for i in range(len(devices)):
    kwh = watts[i] * counts[i] * hours[i] * days[i] / 1000
    total_kwh += kwh
    print(devices[i], round(kwh), "kWh")
print("Total:", round(total_kwh), "kWh")
print("Cost: $" + str(round(total_kwh * RATE, 2)))
