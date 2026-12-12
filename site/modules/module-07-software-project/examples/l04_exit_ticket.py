choices = ["yes", "no"]
counts = [0, 0]
for answer in ["no", "no", "yes"]:
    counts[choices.index(answer)] += 1
print(counts)
