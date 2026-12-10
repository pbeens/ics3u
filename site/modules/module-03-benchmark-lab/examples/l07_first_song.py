import random

names = ["Ana", "Ben", "Cy", "Dee"]
counts = [0, 0, 0, 0]
playlist = list(names)
for turn in range(1000):
    random.shuffle(playlist)
    counts[names.index(playlist[0])] += 1
for i in range(4):
    bar = "#" * (counts[i] // 10)
    print(f"{names[i]:<4}{counts[i]:>5} {bar}")
