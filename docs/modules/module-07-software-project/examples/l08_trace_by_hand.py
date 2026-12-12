def average(values):
    total = 0
    for v in values:
        total += v
    return total / len(values)


print(average([4, 6]))
print(average([]))
