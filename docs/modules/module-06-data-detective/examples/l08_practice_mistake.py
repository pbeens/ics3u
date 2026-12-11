conditions = ["works", "broken", "works"]

working = 0
for condition in conditions:
    if condition == "works":
        working += 1
print("Share working:", working / len(conditions) * 100)
print("Share broken:", broken / len(conditions) * 100)
