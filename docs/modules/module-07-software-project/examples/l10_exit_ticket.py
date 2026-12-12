tests = [("a", 1, 1), ("b", 2, 3), ("c", 4, 4)]
failed = 0
for test_id, expected, actual in tests:
    if expected != actual:
        failed += 1
print(failed)
