import random

random.seed(1)
names = ["Ana", "Ben", "Cy", "Dee"]
counts = [0, 0, 0, 0]
playlist = list(names)
for turn in range(20):
    random.shuffle(playlist)
    counts[names.index(playlist[0])] += 1
for i in range(4):
    print(f"{names[i]:<4}{counts[i]:>3} " + "#" * counts[i])
