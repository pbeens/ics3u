rows = [["device", "year", "condition"],
        ["Desktop", "2014", "broken"],
        ["Laptop", "2021", "works"]]

total_age = 0
for row in rows:
    total_age += 2026 - int(row[1])
print("Total age:", total_age)
