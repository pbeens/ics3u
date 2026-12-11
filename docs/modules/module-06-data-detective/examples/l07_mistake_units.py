watts = 95
hours = 6
rate = 0.12

kwh = watts * hours
print(kwh, "kWh per day")
print("Cost per day: $" + str(round(kwh * rate, 2)))
