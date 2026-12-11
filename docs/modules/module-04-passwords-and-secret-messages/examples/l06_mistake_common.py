COMMON = ["password", "123456", "qwerty", "letmein"]


def is_common(password):
    return password in COMMON


print(is_common("letmein"))
print(is_common("LetMeIn"))
