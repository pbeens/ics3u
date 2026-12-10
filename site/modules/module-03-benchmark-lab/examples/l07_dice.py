import random

counts = [0] * 13
for roll in range(1000):
    total = random.randint(1, 6) + random.randint(1, 6)
    counts[total] += 1
for total in range(2, 13):
    print(f"{total:>2} {counts[total]:>4} " + "#" * (counts[total] // 5))
