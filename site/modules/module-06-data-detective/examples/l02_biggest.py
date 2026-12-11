# Five files from sample-folder/music, copied from a real scan.
names = ["track-01.wav", "track-03.wav", "track-05.wav", "track-07.wav", "track-08.wav"]
sizes = [348706, 125814, 381996, 219646, 368100]

biggest = 0
for i in range(len(sizes)):
    if sizes[i] > sizes[biggest]:
        biggest = i
print("Biggest:", names[biggest], sizes[biggest])
print("Found at index", biggest)
