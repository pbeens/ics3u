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


for p in ["LetMeIn", "tiger", "Tiger42!", "purple ocean lamp"]:
    print(p, score(p))
