import time

# Test 1: counting
start = time.perf_counter()
for i in range(1_000_000):
    pass
count_time = time.perf_counter() - start

# Test 2: building a long string
start = time.perf_counter()
text = ""
for i in range(100_000):
    text += "x"
string_time = time.perf_counter() - start

# Test 3: finding the primes below 5000
start = time.perf_counter()
primes = 0
for n in range(2, 5000):
    is_prime = True
    for d in range(2, n):
        if n % d == 0:
            is_prime = False
            break
    if is_prime:
        primes += 1
prime_time = time.perf_counter() - start

print(f"{'Counting':<10}{count_time:>8.3f} s")
print(f"{'Strings':<10}{string_time:>8.3f} s")
print(f"{'Primes':<10}{prime_time:>8.3f} s  ({primes} found)")
