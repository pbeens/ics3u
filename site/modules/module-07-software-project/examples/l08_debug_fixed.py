sizes = [30, 10, 20]
total = 0
for i in range(len(sizes)):
    total += sizes[i]
    print("i =", i, "total =", total)
print("Total:", total)
print("Expected: 60")
