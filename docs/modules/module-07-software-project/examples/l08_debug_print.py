# Find the bug by printing the state of the variables inside the loop.
sizes = [30, 10, 20]
total = 0
for i in range(1, len(sizes)):
    total += sizes[i]
    print("i =", i, "total =", total)
print("Total:", total)
print("Expected: 60")
