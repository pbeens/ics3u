import time


def count_to(n):
    for i in range(n):
        pass


def time_it(n):
    start = time.perf_counter()
    count_to(n)
    return time.perf_counter() - start


for n in [100_000, 1_000_000, 10_000_000]:
    print(f"{n:>12,}: {time_it(n):.3f} s")
