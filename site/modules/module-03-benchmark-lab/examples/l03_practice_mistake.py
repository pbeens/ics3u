n = 9
for d in range(2, n):
    is_prime = True
    if n % d == 0:
        is_prime = False
print(n, "is prime:", is_prime)
