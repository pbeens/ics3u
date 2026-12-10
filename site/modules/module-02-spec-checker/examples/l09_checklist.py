checks = [
    ["Cores", 8, 4],
    ["RAM in GB", 16, 8],
    ["Free space in GB", 35, 50],
]
passed = 0
for name, have, need in checks:
    if have >= need:
        print(f"{name:<18}{have:>4} /{need:>4}  PASS")
        passed = passed + 1
    else:
        print(f"{name:<18}{have:>4} /{need:>4}  FAIL")
print(f"{passed} of {len(checks)} requirements met")
