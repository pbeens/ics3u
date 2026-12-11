def check(label, actual, expected):
    """
    Print PASS or FAIL for one test.
    """
    if actual == expected:
        print("PASS", label)
    else:
        print("FAIL", label)


sizes = [10, 20, 30]
check("count", len(sizes), 3)
check("last", sizes[len(sizes) - 1], 20)
check("empty", len([]), 0)
