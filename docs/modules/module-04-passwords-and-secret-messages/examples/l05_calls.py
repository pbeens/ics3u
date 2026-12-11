def has_upper(text):
    return text.lower() != text


def has_lower(text):
    return text.upper() != text


def mixed_case(text):
    return has_upper(text) and has_lower(text)


print(mixed_case("tiger"))
print(mixed_case("Tiger"))
