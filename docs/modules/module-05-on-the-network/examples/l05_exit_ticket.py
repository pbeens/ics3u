for x in [2, 0]:
    try:
        print(10 // x)
    except ZeroDivisionError:
        print("zero")
print("done")
