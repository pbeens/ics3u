def total_size(sizes):
    """
    Return the total of a list of sizes.
    """
    total = 0
    for size in sizes:
        total += size
    return total


def check(label, actual, expected):
    """
    Print PASS or FAIL for one test.
    """
    if actual == expected:
        print("PASS", label)
    else:
        print("FAIL", label, "- expected", expected, "but got", actual)


check("empty folder", total_size([]), 0)
check("one file", total_size([500]), 500)
check("zero-byte file", total_size([0, 0]), 0)
check("three files", total_size([100, 200, 300]), 600)
