# Print the average lap time (should be about 12.04)
laps = [12.1, 11.8, 12.4, 11.9, 12.0]
total = 0
i = 0
while i < len(laps):
    total += laps[i]
print("Average:", total / len(laps))
