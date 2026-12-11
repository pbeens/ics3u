# Three files from sample-folder/old-stuff.
names = ["old-notes-4.txt", "old-notes-5.txt", "old-notes-7.txt"]
sizes = [146, 313, 169]

biggest = sizes[0]
for i in range(len(sizes)):
    if sizes[i] > sizes[biggest]:
        biggest = i
print("Biggest:", names[biggest])
