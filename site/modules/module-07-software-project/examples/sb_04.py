def report(label, value):
    return label + ": " + str(value)


def total(values):
    t = 0
    for v in values:
        t += v
    return t


print(report("Sum", total([3, 4, 5])))
print(report("Empty", total([])))
