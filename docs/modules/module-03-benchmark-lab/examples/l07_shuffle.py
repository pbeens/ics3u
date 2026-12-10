import random

random.seed(7)
playlist = ["Ana", "Ben", "Cy", "Dee"]
for turn in range(3):
    random.shuffle(playlist)
    print(playlist)
