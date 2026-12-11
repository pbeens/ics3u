def has_symbol(text):
    for ch in text:
        if not ch.isalnum():
            return True
    return False


print(has_symbol("tiger!"))
print(has_symbol(42))
