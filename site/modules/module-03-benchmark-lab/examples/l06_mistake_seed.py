import random

for roll in range(5):
    random.seed(1)
    print(random.randint(1, 6), end=" ")
print()
