import os

# Seven file names from the sample folder.
names = ["IMG_1534.png", "old-notes-9.txt", "track-01.wav", "IMG_8956.png",
         "practice_01.py", "old-notes-3.txt", "IMG_7101.png"]

kinds = []
counts = []
for name in names:
    kind = os.path.splitext(name)[1]
    if kind not in kinds:
        kinds.append(kind)
        counts.append(0)
    counts[kinds.index(kind)] += 1
print(kinds)
print(counts)
