# Design A: one program, one loop, everything inline.
names = ["track-01.wav", "track-03.wav", "track-05.wav", "track-07.wav", "track-08.wav"]
sizes = [348706, 125814, 381996, 219646, 368100]

total = 0
biggest = 0
for i in range(len(sizes)):
    total += sizes[i]
    if sizes[i] > sizes[biggest]:
        biggest = i
print(len(names), "files,", total, "bytes")
print("Biggest:", names[biggest])
