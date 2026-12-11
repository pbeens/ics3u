row = ["Desktop computer", "95", "30", "6", "190"]    # one row read from a CSV file

kwh = row[1] * int(row[3]) / 1000
print(row[0], kwh, "kWh per computer, per day")
