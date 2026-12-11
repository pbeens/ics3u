watts = 95        # a desktop computer, roughly
hours = 6         # hours on per school day
rate = 0.12       # dollars per kWh: an example, look up the real rate

kwh = watts * hours / 1000
print(kwh, "kWh per day")
print("Cost per day: $" + str(round(kwh * rate, 2)))
