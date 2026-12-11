conditions = ["works", "broken", "works", "repairable"]

working = 0
for condition in conditions:
    if condition == "works":
        working += 1
print(working, "of", len(conditions))
print(round(working / len(conditions) * 100), "%")
