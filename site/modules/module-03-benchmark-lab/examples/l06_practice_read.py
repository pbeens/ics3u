import random

random.seed(10)
heads = 0
for flip in range(10):
    if random.randint(0, 1) == 1:
        heads += 1
print("Heads:", heads, "of 10")
