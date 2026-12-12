rows = ["19:00,90", "07:00,-1", "19:00,70"]
good = []
for row in rows:
    time, ms = row.split(",")
    if int(ms) >= 0:
        good.append(int(ms))
print(good)
print(sum(good) / len(good))
