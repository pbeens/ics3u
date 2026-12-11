sizes = [40, 40, 10]

biggest = 0
for i in range(len(sizes)):
    if sizes[i] > sizes[biggest]:
        biggest = i
print(biggest)
print(len(sizes) == 0)
