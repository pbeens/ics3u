# Count the primes from 2 to 13 (should be 6: 2, 3, 5, 7, 11, 13)
count = 0
for n in range(2, 13):
    is_prime = True
    for d in range(2, n):
        if n % d == 0:
            is_prime = False
    if is_prime:
        count += 1
print("Primes:", count)
