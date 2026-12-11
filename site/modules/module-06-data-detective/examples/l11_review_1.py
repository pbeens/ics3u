sizes = [40, 90, 15, 90]

biggest = 0
total = 0
for i in range(len(sizes)):
    total += sizes[i]
    if sizes[i] > sizes[biggest]:
        biggest = i
print(biggest, total)
