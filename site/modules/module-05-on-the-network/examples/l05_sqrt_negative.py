import math

for n in [16, -4]:
    try:
        print(n, math.sqrt(n))
    except ValueError:
        print(n, "has no real square root")
