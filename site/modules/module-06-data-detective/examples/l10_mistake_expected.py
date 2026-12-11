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


check("two small files", total_size([1500, 2500]), 3000)
check("big and small", total_size([1000000, 1]), 1000001)
