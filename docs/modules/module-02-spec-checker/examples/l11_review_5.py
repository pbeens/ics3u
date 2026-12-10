answer = "  YES".strip().lower()
score = 0
if answer == "yes":
    score = score + 2
if answer == "y":
    score = score + 1
print(answer, score)
