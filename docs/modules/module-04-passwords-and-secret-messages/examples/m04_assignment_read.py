def describe_password(password):
    kinds = 0
    if password.lower() != password:
        kinds += 1
    if password.upper() != password:
        kinds += 1
    for ch in password:
        if ch.isdigit():
            kinds += 1
            break
    return f"{len(password)} characters, {kinds} of 3 kinds"


print(describe_password("tiger"))
print(describe_password("Tiger42"))
print(describe_password("42"))
