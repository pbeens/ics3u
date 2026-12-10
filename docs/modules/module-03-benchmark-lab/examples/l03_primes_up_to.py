count = 0
for n in range(2, 21):
    is_prime = True
    for d in range(2, n):
        if n % d == 0:
            is_prime = False
    if is_prime:
        print(n, end=" ")
        count += 1
print()
print(count, "primes")
