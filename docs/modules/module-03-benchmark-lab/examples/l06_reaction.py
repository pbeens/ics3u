import random
import time

print("Press Enter as soon as you see GO!")
input("Ready? Press Enter to start.")
wait = random.uniform(2, 5)
time.sleep(wait)
start = time.perf_counter()
input("GO!")
reaction = time.perf_counter() - start
print(f"Your reaction time: {reaction * 1000:.0f} ms")
