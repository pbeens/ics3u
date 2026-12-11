speeds = [50, 0, 25]
for s in speeds:
    try:
        print(100 / s)
    except ValueError:
        print("bad speed")
