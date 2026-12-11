watts = [100, 20]
hours = [5, 10]

total = 0
for i in range(len(watts)):
    total += watts[i] * hours[i] / 1000
print(total)
print(round(total * 0.1, 2))
print(watts[2])
