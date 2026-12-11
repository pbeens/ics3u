COMMON = ["password", "123456", "qwerty", "letmein", "iloveyou"]


def has_digit(text):
    for ch in text:
        if ch.isdigit():
            return True
    return False


def has_upper(text):
    for ch in text:
        if ch.isupper():
            return True
    return False


def has_symbol(text):
    for ch in text:
        if not ch.isalnum():
            return True
    return False


def score(password):
    if password.lower() in COMMON:
        return 0
    points = 0
    if len(password) >= 8:
        points += 1
    if len(password) >= 12:
        points += 1
    if has_digit(password):
        points += 1
    if has_upper(password):
        points += 1
    if has_symbol(password):
        points += 1
    return points


def check(password, expected):
    actual = score(password)
    if actual == expected:
        result = "PASS"
    else:
        result = "FAIL"
    print(f"{password:<20}{expected:>9}{actual:>7}  {result}")


print(f"{'Password':<20}{'Expected':>9}{'Actual':>7}")
check("qwerty", 0)
check("tiger", 0)
check("tigers42", 2)
check("Tiger42!", 4)
check("Tiger42!Tiger", 5)
