names = ["screen-time-alex.csv", "lab-power-readings.csv", "screen-time-sam.csv"]
sizes = [692, 7895, 2050]

big = []
for i in range(len(names)):
    if sizes[i] > 1000:
        big.append(names[i])
print(len(big), "files over 1 KB:")
print(big)
