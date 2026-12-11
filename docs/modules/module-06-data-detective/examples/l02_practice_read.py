# Three files from sample-folder/data.
names = ["lab-power-readings.csv", "screen-time-alex.csv", "screen-time-maya.csv"]
sizes = [7895, 692, 1308]

lowest = 0
total = 0
for i in range(len(sizes)):
    total += sizes[i]
    if sizes[i] < sizes[lowest]:
        lowest = i
print(names[lowest], "is the smallest")
print("Together:", total, "bytes")
