# Three survey questions about a family's Downloads folder, answered by 6 people.
answers = ["often", "never", "often", "sometimes", "often", "never"]

choices = ["often", "sometimes", "never"]
counts = [0, 0, 0]
for answer in answers:
    i = choices.index(answer)
    counts[i] += 1

for i in range(len(choices)):
    print(choices[i], counts[i])
print("Most common:", choices[counts.index(max(counts))])
