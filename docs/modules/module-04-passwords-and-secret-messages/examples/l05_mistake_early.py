def has_digit(text):
    for ch in text:
        if ch.isdigit():
            return True
        else:
            return False


print(has_digit("7up"))
print(has_digit("up7"))
