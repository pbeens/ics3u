import time

n = 1_000_000

start = time.perf_counter()
total = 0
for number in range(1, n + 1):
    total = total + number
loop_seconds = time.perf_counter() - start

start = time.perf_counter()
formula_total = n * (n + 1) // 2
formula_seconds = time.perf_counter() - start

print(f"Loop:    {total} in {loop_seconds:.4f} s")
print(f"Formula: {formula_total} in {formula_seconds:.6f} s")
print("Same answer:", total == formula_total)
