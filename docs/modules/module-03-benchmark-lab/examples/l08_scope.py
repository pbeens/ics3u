total = 100


def add_tax(price):
    total = price * 1.13
    return total


print(round(add_tax(50), 2))
print(total)
