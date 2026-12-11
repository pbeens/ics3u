def average(times):
    try:
        return sum(times) / len(times)
    except ZeroDivisionError:
        return 0


print(average([20.0, 30.0]))
print(average([]))
