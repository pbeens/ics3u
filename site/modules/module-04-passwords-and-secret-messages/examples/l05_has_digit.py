def has_digit(text):
    for ch in text:
        if ch.isdigit():
            return True
    return False


print(has_digit("tiger"))
print(has_digit("tiger42"))
