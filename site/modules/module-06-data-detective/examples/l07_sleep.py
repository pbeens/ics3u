RATE = 0.12         # dollars per kWh: an example, look up the real rate
watts_on = 95       # a desktop that is on but idle
watts_sleep = 3     # the same desktop asleep
idle_hours = 3      # idle hours per school day
computers = 30
days = 190

saved_kwh = (watts_on - watts_sleep) * idle_hours * computers * days / 1000
print(round(saved_kwh), "kWh saved per year")
print("$" + str(round(saved_kwh * RATE, 2)), "saved per year")
