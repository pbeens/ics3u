sizes = [40, 90, 15, 90]
biggest = 0
for i in range(len(sizes)):
    if sizes[i] > sizes[biggest]:
        biggest = i
print(biggest)
sizes.insert(1, 60)
print(sizes)
print(sizes.pop())
