checks = [
    ["Cores", 2, 4],
    ["RAM in GB", 8, 8],
]
passed = 0
for name, have, need in checks:
    if have >= need:
        print(name, "PASS")
        passed = passed + 1
    else:
        print(name, "FAIL")
print(passed, "passed")
