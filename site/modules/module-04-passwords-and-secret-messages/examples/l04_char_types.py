password = "Tiger42!"    # a made-up password
upper = 0
lower = 0
digits = 0
other = 0
for ch in password:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1
    elif ch.isdigit():
        digits += 1
    else:
        other += 1
print("Upper:", upper, "Lower:", lower, "Digits:", digits, "Other:", other)
