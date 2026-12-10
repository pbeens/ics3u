import random

low = 1
high = 6
roll = random.randint(low, high)
print(roll >= low and roll <= high)
print(type(roll))
print(type(random.uniform(low, high)))
