values = ["12", "x", "30", "-"]
good = []
for v in values:
    try:
        good.append(int(v))
    except ValueError:
        print("Skipped", v)
print(good, sum(good))
