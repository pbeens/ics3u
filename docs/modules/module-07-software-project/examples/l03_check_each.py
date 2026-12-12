# A tiny test every team can run on its own function before combining.
def storage_checks():
    return ["Storage", "Free"], ["11 percent", "55 GB"], ["WARN", "OK"]


def check(name, passed):
    if passed:
        print("PASS", name)
    else:
        print("FAIL", name)


labels, values, ratings = storage_checks()
check("three lists come back", True)
check("lists are the same length", len(labels) == len(values) == len(ratings))
check("ratings are allowed words", all(r in ["OK", "WARN", "FAIL"] for r in ratings))
check("no label is empty", "" not in labels)
