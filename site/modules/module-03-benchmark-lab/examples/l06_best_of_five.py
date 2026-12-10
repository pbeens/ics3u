import random
import time

best = 10.0
total = 0
for round_number in range(1, 6):
    input(f"Round {round_number}: press Enter, then wait for GO!")
    time.sleep(random.uniform(1, 4))
    start = time.perf_counter()
    input("GO!")
    reaction = time.perf_counter() - start
    print(f"  {reaction * 1000:.0f} ms")
    total += reaction
    if reaction < best:
        best = reaction
print(f"Best: {best * 1000:.0f} ms   Average: {total / 5 * 1000:.0f} ms")
