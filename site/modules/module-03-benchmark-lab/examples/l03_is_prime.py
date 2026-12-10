n = 21
is_prime = True
for d in range(2, n):
    if n % d == 0:
        is_prime = False
print(n, "is prime:", is_prime)
